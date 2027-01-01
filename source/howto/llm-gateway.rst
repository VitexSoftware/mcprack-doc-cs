LLM gateway: výběr modelu, ceník a spotřeba
===========================================

LLM gateway staví mcprack mezi klienty a LLM server. Cline, webový chat,
policy-agent i multiflexi-llm pak nevolají ``llama-server`` přímo, ale
``https://mcprack.example.com/llm/v1`` (OpenAI-kompatibilní API). Gateway:

- nabízí **více modelů**; uživatel volí polem ``model`` v požadavku, pouze
  z modelů, které mu povolíte,
- každé volání zapíše do **ledgeru** ``llm_usage`` — tokeny (včetně tokenů
  z cache), čas serveru, klienta a **cenu**,
- ukáže ceny klientům: Cline pak místo ``$0.00`` zobrazuje odhad nákladů úlohy.

Ledger je podkladem pro účtování LLM služeb.

Jak to funguje
--------------

.. code-block:: text

   Cline / chat / policy-agent / MultiFlexi
        │  Authorization: Bearer <osobní klíč, scope llm:access>
        ▼
   mcprack /llm/v1  ── alias modelu → id modelu na serveru, zápis do llm_usage
        │  Authorization: Bearer <LLM_UPSTREAM_API_KEY>
        ▼
   llama-server (router mód, model se načte podle požadavku)

- Klient posílá **alias** modelu (např. ``qwen3.5-27b``); gateway ho přepíše na
  id, které zná LLM server, a v odpovědi vrátí zpět alias.
- U streamu gateway vynutí ``stream_options.include_usage``, aby server
  v posledním chunku poslal spotřebu. Přeruší-li klient stream, záznam má stav
  ``aborted`` a obsahuje to, co server do té doby nahlásil.
- Cena se ukládá i se sazbami platnými v okamžiku volání; pozdější změna ceníku
  historii nemění.
- Tokeny z cache promptu (``prompt_tokens_details.cached_tokens``) se účtují
  sazbou ``cacheRead``.

LLM server v router módu
------------------------

``llama-server`` načítá model podle pole ``model`` v požadavku, pokud běží
s ``--models-preset``. Příklad ``/etc/llama-server/models.ini``:

.. code-block:: ini

   [qwen3.5-27b]
   model = /var/lib/llm/Qwen_Qwen3.5-27B-Q5_K_M.gguf
   ctx-size = 32768
   cache-type-k = q8_0
   cache-type-v = q8_0
   flash-attn = on

   [qwen3.5-9b]
   model = /var/lib/llm/Qwen3.5-9B-Q6_K.gguf
   ctx-size = 131072

Spusťte server s presetem, klíči a metrikami, např. v
``/etc/llama-server/<instance>.env``:

.. code-block:: bash

   LLAMA_ARGS="--host 0.0.0.0 --port 8080 --models-preset /etc/llama-server/models.ini \
     --models-max 1 --models-autoload --api-key-file /etc/llama-server/keys \
     --metrics -ngl 99 -np 1 --jinja"

- ``--models-max 1``: na GPU je vždy jeden model; přepnutí trvá desítky sekund.
  Doba načtení se neúčtuje, ale prodlužuje odpověď — proto uživatelům povolte
  jen modely, které skutečně potřebují.
- ``--api-key-file``: llama-server nepřijme požadavek bez klíče, takže ho nikdo
  neobejde mimo gateway.

Zapnutí gateway
---------------

Do ``/etc/mcprack/env``:

.. code-block:: bash

   LLM_UPSTREAM_BASE_URL=http://llm.example.com:8080/v1
   LLM_UPSTREAM_API_KEY_FILE=/etc/mcprack/llm-upstream.key
   # nebo LLM_UPSTREAM_API_KEY=...
   LLM_UPSTREAM_TIMEOUT=600

Více LLM serverů
~~~~~~~~~~~~~~~~

Modely ``local`` mohou běžet na několika strojích s llama.cpp, na každém s
vlastní sadou modelů. ``LLM_UPSTREAM_*`` zůstává backendem jménem ``local``,
další se přidávají na stránce **Správa → LLM backendy**, přes
``GET``/``POST /api/v1/admin/llm/backends`` a ``PUT``/``DELETE …/backends/<name>``
nebo z příkazové řádky:

.. code-block:: bash

   sudo mcprack llm backend add gpu2 --url http://10.0.0.2:8080/v1 --max-parallel 4 --api-key-file -
   sudo mcprack llm sync                  # nebo: llm sync --backend gpu2
   sudo mcprack llm backend list
   sudo mcprack llm backend test gpu2
   sudo mcprack llm backend set gpu2 --disable

.. figure:: /_static/screenshots/admin-llm-backends.png
   :alt: Správa → LLM backendy
   :width: 100%

   Správa → LLM backendy

Spojení se všemi zdroji ověříte na stránce **Source LLM Diagnostics** tlačítkem
**Test source LLM connectivity**. Když je všechno v pořádku, má každý zdroj
výsledek *reachable* a vypsané své modely:

.. figure:: /_static/screenshots/admin-llm-diagnostics.png
   :alt: Source LLM Diagnostics po úspěšném testu
   :width: 100%

   Source LLM Diagnostics po úspěšném testu

Model nabízený více backendy je v katalogu **jen jednou** a má jednu cenu. Pro
každé volání mcprack vybírá v tomto pořadí: stroj s volným slotem
(``max_parallel``, zadejte hodnotu ``--parallel`` z llama-server), stroj, který
témuž uživateli a klientovi odpověděl v posledních 10 minutách (prompt cache),
stroj s již načteným modelem, a nakonec nejméně vytížený s nižší ``priority``.
Když se stroj nedá kontaktovat nebo vrátí 502/503/504, volání převezme další a
nedostupný se 30 s vynechává. Odmítnutý požadavek ani požadavek, kterému během
výpočtu vypršel čas, se neopakuje.

- Pod jedním id modelu musí na všech strojích běžet tentýž model ve stejné
  kvantizaci; mcprack to neověří. Stroj s menším kontextem se použije jen tehdy,
  když volání nemůže převzít jiný (stránka **LLM modely** na to upozorní).
- Jedno volání běží na jednom stroji: více strojů znamená více souběžných
  volání, ne rychlejší odpověď ani větší model.
- Každé běžící volání drží vlákno gunicornu; s více stroji zvyšte
  ``GUNICORN_THREADS``. Na příliš malý počet upozorní stránka **Source LLM
  Diagnostics**.
- Ledger spotřeby zaznamenává backend (``llm usage --group-by backend``, jen
  pro správce). Klíče se ukládají šifrovaně a znovu se nezobrazují.

OpenRouter.ai jako druhý upstream
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Vedle lokálního serveru (nebo místo něj) může gateway obsluhovat modely z
`OpenRouteru <https://openrouter.ai>`_. Každý model má ``provider`` (``local``
nebo ``openrouter``); uživatelé vybírají z obou přes stejné ``/llm/v1`` a stejný
osobní klíč. Klíč OpenRouteru zůstává na serveru.

.. code-block:: bash

   LLM_OPENROUTER_API_KEY_FILE=/etc/mcprack/openrouter.key   # nebo LLM_OPENROUTER_API_KEY=...
   LLM_OPENROUTER_MARGIN=0.3          # přirážka k cenám OpenRouteru (0.3 = +30 %)
   # volitelně: LLM_OPENROUTER_BASE_URL, LLM_OPENROUTER_TIMEOUT (120),
   # LLM_OPENROUTER_APP_URL (výchozí PUBLIC_BASE_URL), LLM_OPENROUTER_APP_TITLE (mcprack)

.. code-block:: bash

   sudo mcprack llm sync --provider openrouter     # načte stovky modelů, všechny vypnuté
   sudo mcprack llm model set anthropic/claude-sonnet-4.5 --enable

``llm sync`` převezme z OpenRouteru ceny (za milion tokenů, plus marže), velikost
kontextu a podporu obrázků a uvažování; takové modely dál sledují ceník
OpenRouteru (``price_auto``), dokud cenu nenastavíte ručně. Ledger účtuje podle
ceníku a navíc ukládá, co OpenRouter skutečně naúčtoval (``usage.cost``;
``mcprack llm usage`` to ukazuje jako *upstream*), takže lze zkontrolovat marži.
Provider bez klíče žádné modely nenabízí.

Ledger nikdy neúčtuje méně, než kolik naúčtoval OpenRouter, plus marže
(``usage.cost`` × (1 + ``LLM_OPENROUTER_MARGIN``)). Tím pokryje poplatky, které
cena za token nevyjádří: obrázky, webové vyhledávání a zápis do cache. Ceny
OpenRouteru neměňte ručně — marži řiďte jen proměnnou ``LLM_OPENROUTER_MARGIN``
a ceny nechte přepočítat příkazem ``llm sync``.

Pak nabídněte modely:

.. code-block:: bash

   sudo mcprack db upgrade
   sudo mcprack llm model add qwen3.5-27b --upstream qwen3.5-27b \
     --name "Qwen3.5 27B" --context-window 32768 --default
   sudo mcprack llm model add qwen3.5-9b --upstream qwen3.5-9b --context-window 131072
   sudo mcprack llm model list

Instalace, která dosud nabízela jen ``RECOMMENDED_LLM_MODEL``, převezme tento
model příkazem ``sudo mcprack llm seed``.

Se zapnutou gateway vrací ``GET /api/v1/me/agent`` adresu gateway, seznam
povolených modelů s cenami a místo sdíleného klíče ``api_key: null``
a ``api_key_endpoint``. ``RECOMMENDED_LLM_API_KEY`` se už nerozdává.

Synchronizace seznamu modelů s LLM serverem
-------------------------------------------

Gateway umí sladit svou tabulku modelů s tím, co LLM server vypisuje na
``GET /models``:

.. code-block:: bash

   sudo mcprack llm sync           # --quiet pro cron/systemd
   # nebo: Admin → LLM modely → Load models from upstream

- Model, který server nabízí a mcprack ho nezná, se vytvoří **vypnutý**
  (alias = id u upstreamu), takže se nic nezveřejní, dokud mu nenastavíte cenu
  a nezapnete ho.
- Známý model, který ze serveru zmizí, se označí jako **nedostupný**: uživatelé
  ho nevidí a gateway ho odmítne, ale nastavení, oprávnění i historie spotřeby
  zůstanou. Jakmile ho server znovu vypíše, je zase dostupný.
- Je-li server nedostupný nebo nevypíše žádný model, nic se nezmění.

Balíček pro Debian dodává ``llm-sync.service`` a ``llm-sync.timer``, které
synchronizaci spouštějí každých 10 minut (ověříte
``systemctl list-timers '*llm-sync*'``; nebyl-li časovač po instalaci zapnut,
zapněte ho). Synchronizace vyžaduje ``LLM_UPSTREAM_BASE_URL`` (a případně klíč).
V demo instanci je zablokovaná a ve webu vyžaduje, stejně jako jiné
administrátorské změny, nedávné přihlášení.

Zapnutí a ocenění modelů (web)
------------------------------

**Správa → LLM models** vypíše každý model se stavem, kontextovým oknem a cenou.
Tlačítkem **Upravit** model zapnete a nastavíte jeho ceny bez příkazové řádky:

.. figure:: /_static/screenshots/admin-llm.png
   :alt: Správa → LLM models
   :width: 100%

   Správa → LLM models

.. figure:: /_static/screenshots/admin-llm-model-edit.png
   :alt: Správa → LLM models → Upravit
   :width: 100%

   Správa → LLM models → Upravit

Formulář nastavuje totéž co ``mcprack llm model set``:

- **Zapnutý** model nabídne uživatelům, **Výchozí model** z něj udělá výchozí.
  Model, který server už nenabízí (*gone upstream*), zapnout nelze.
- **Ceny** jsou v USD za milion tokenů (vstup, výstup, čtení z cache). Ruční
  změna ceny vypne volbu *Udržovat ceny podle poskytovatele*, takže ji
  ``llm sync`` už nepřepíše; cenu neměňte, pokud má model dál sledovat ceník
  poskytovatele.
- **Kontextové okno**, **max. vstupní/výstupní tokeny**, **obrázky**, **úrovně
  uvažování** a **vypnutí thinking** popisují schopnosti modelu (viz *Volba
  uvažování* níže).

Uložení vyžaduje nedávné přihlášení jako ostatní citlivé změny správce a zapíše
se do auditního logu. Demo instance ho odmítne.

Vlastní klíč (web)
------------------

Je-li gateway zapnutá, každý přihlášený uživatel najde v postranním panelu
**LLM gateway** (``/account/llm``). Vyberte agenta (Cline, OpenCode, Hermes
Agent nebo libovolného klienta s OpenAI API), případně název stroje, a mcprack
vytvoří klíč jen s rozsahem ``llm:access`` a ukáže hotové nastavení pro daného
agenta. Klíč se zobrazí **jednou**; vytvoření dalšího pro stejného agenta
a stroj předchozí zneplatní a klíče lze na téže stránce zrušit. Osobní tokeny
pro jiné účely (``mcprack-sync-*``, MCP relay) jsou na ``/account/tokens``.

.. figure:: /_static/screenshots/account-llm.png
   :alt: LLM gateway: adresa a modely, nový klíč s nastavením agenta a seznam klíčů
   :width: 100%

   Adresa a modely, právě vytvořený klíč s nastavením a vaše klíče

Makra v prostředí serveru
-------------------------

MCP server zaregistrovaný v mcpracku může gateway volat také — a jeho tokeny se
pak napočítají uživateli, který ho používá. Místo pevných hodnot vložte do
proměnných prostředí serveru (Správa → Servery → Upravit → *Environment
Variables*) tato makra:

.. code-block:: bash

   OPENAI_BASE_URL={MCPRACK_LLM_URL}
   OPENAI_API_KEY={MCPRACK_LLM_KEY}
   LOCAL_MODEL_NAME=qwen3.5-27b      # alias, který smí uživatel použít

- ``{MCPRACK_LLM_URL}`` se při každém čtení konfigurace nahradí hodnotou
  ``PUBLIC_BASE_URL`` + ``/llm/v1``. Uložené zůstává makro, takže adresa
  následuje změnu ``PUBLIC_BASE_URL``.
- ``{MCPRACK_LLM_KEY}`` je osobní klíč gateway uživatele, pro kterého instance
  serveru běží. mcprack ho vydá při prvním startu instance daného uživatele,
  surový klíč drží jen v soukromém stavu proxy (``/run/mcprack``) a znovu ho
  použije, dokud je token platný. Klíč se objeví na ``/account/llm`` jako
  ``llm:mcp-<název serveru>`` a lze ho tam zrušit; další start vydá nový. Každé
  volání se zapíše do ``llm_usage`` pod tímto uživatelem, takže
  ``group_by=user`` ukáže, kdo co spotřeboval.

Makra platí pro servery, které mcprack spouští jako lokální příkaz (stdio);
u čistě síťového serveru (jen ``url``) se ``{MCPRACK_LLM_KEY}`` nenahradí.
Neznámé makro zůstane beze změny, aby překlep zůstal vidět v prostředí procesu.
``{MCPRACK_LLM_KEY}`` potřebuje nakonfigurovanou gateway (``LLM_UPSTREAM_*``
nebo ``LLM_OPENROUTER_*``); obě makra potřebují ``PUBLIC_BASE_URL``.

Volba uvažování
---------------

Model může chatu nabídnout výběr uvažování: ``--reasoning-efforts
low,medium,high`` (posílá se jako ``reasoning_effort``) a/nebo
``--thinking-toggle`` (přidá „Off“, posílá se jako
``chat_template_kwargs: {"enable_thinking": false}``); nastavuje se
``mcprack llm model add|set`` nebo admin API. Smí-li uživatel více modelů,
chat v hlavičce nabídne výběr modelu a cena konverzace se počítá po voláních
podle ceníku modelu, který odpověděl.

Kdo smí který model
-------------------

Uživatel bez omezení smí všechny povolené modely. Omezení nastavíte takto:

.. code-block:: bash

   sudo mcprack llm model grant alice qwen3.5-9b      # jen tento model
   sudo mcprack llm model grant alice                 # zase všechny
   sudo mcprack llm model set qwen3-14b --disable     # model nikomu nenabízet

Klíče
-----

Gateway přijímá osobní API token se scope ``llm:access`` (nebo neomezený
token). Klient si vlastní klíč vydá přes ``POST /api/v1/me/llm-key``
(``{"client": "cline", "host": "pc1"}``). Volající token potřebuje scope
``llm:access`` nebo ``tokens:manage``. Starší klíč téhož klienta a počítače
se tím zneplatní. Platnost se řídí ``API_TOKEN_DEFAULT_EXPIRY_DAYS``
a nepřekročí platnost tokenu, který klíč vydal.

- **Cline**: ``mcprack-sync-cline`` si klíč vydá a obnoví sám
  (:doc:`../clients/sync-cline`). Synchronizačnímu tokenu přidejte scope
  ``llm:access``.
- **policy-agent**: klíč tenanta uložte do souboru a v tenantovi uveďte
  ``llm: {base_url: https://mcprack.example.com/llm/v1, model: qwen3.5-27b,
  api_key_file: /etc/policy-agent/secrets/<tenant>.llm-key}``.
- **multiflexi-llm**: s ``MCPRACK_USE_RECOMMENDED_LLM=1`` použije přímo
  ``MCPRACK_TOKEN`` (potřebuje ``llm:access``), viz
  :doc:`connect-multiflexi-llm`.

Klient se v ledgeru eviduje podle hlavičky ``X-MCPRack-Client``, jinak podle
názvu tokenu.

Ceník: nákladová cena
---------------------

Ceny jsou v **USD za milion tokenů** — jednotka, kterou Cline zobrazuje.
Nastavíte je ručně (``mcprack llm model set qwen3.5-27b --price-input 0.6
--price-output 11 --price-cache-read 0.06``), nebo je spočítáte z nákladů:

.. code-block:: text

   hodinový náklad [Kč] = příkon [kW] × cena kWh + pořizovací cena / (životnost [h] × vytížení)
   input  [USD / 1M]    = hodinový náklad / (tokeny promptu za hodinu)   × (1 + marže) / kurz USD
   output [USD / 1M]    = hodinový náklad / (generované tokeny za hodinu) × (1 + marže) / kurz USD
   cacheRead            = input × LLM_PRICE_CACHE_READ_SHARE

Tento výpočet platí pro lokální modely (provider ``local``). Ceny modelů
z OpenRouteru se řídí jeho ceníkem, viz výše.

Parametry jsou v ``/etc/mcprack/env``. Každý lze přepsat volbou příkazu.

.. list-table::
   :header-rows: 1
   :widths: 38 14 48

   * - Proměnná
     - Výchozí
     - Význam
   * - ``LLM_PRICE_POWER_W``
     - 450
     - příkon serveru pod zátěží [W]
   * - ``LLM_PRICE_KWH_CZK``
     - 6
     - cena 1 kWh [Kč]
   * - ``LLM_PRICE_CAPEX_CZK``
     - 60000
     - pořizovací cena hardwaru [Kč]
   * - ``LLM_PRICE_LIFETIME_YEARS``
     - 3
     - životnost hardwaru [roky]
   * - ``LLM_PRICE_UTILIZATION``
     - 0.3
     - podíl času, kdy server pracuje (0–1)
   * - ``LLM_PRICE_MARGIN``
     - 0.3
     - marže (0.3 = +30 %)
   * - ``LLM_PRICE_CACHE_READ_SHARE``
     - 0.1
     - cena čtení z cache jako podíl ceny vstupu
   * - ``LLM_PRICE_USD_CZK``
     - 21
     - kurz ČNB [Kč za 1 USD]; udržujte aktuální

Příklad s výchozími hodnotami: elektřina stojí 0,45 kW × 6 Kč = 2,70 Kč/h,
odpis hardwaru 60 000 / (3 × 8 760 h × 0,3) = 7,61 Kč/h, dohromady 10,31 Kč/h.
Při rychlosti 500 tok/s pro prompt a 30 tok/s pro generování vychází vstup
na ≈ $0,35 a výstup na ≈ $5,91 za milion tokenů. Nejvíc cenu ovlivňuje
``LLM_PRICE_UTILIZATION``: odpis hardwaru se dělí jen hodinami, kdy server
skutečně pracuje. Při vytížení 1,0 by hodinový náklad klesl na 4,98 Kč.

Doporučený postup:

#. Nastavte parametry podle skutečného serveru (příkon pod zátěží, cena
   hardwaru, aktuální kurz).
#. Nechte model chvíli běžet přes gateway, aby ledger nasbíral časy volání.
#. Spusťte ``llm calibrate`` a zkontrolujte vypsané rychlosti a ceny.
#. Zapište je volbou ``--apply``.
#. Případně ceny doladíte ručně v **Správa → LLM models**; ruční změna ceny
   vypne automatické přeceňování.

.. code-block:: bash

   # při známé rychlosti (tokeny/s)
   sudo mcprack llm price-calc --prompt-tps 400 --generation-tps 16
   # z rychlosti naměřené v ledgeru za posledních 30 dní; --apply zapíše ceny
   sudo mcprack llm calibrate --days 30
   sudo mcprack llm calibrate --days 30 --apply

``calibrate`` vychází z časů, které llama-server hlásí u každého volání
(``prompt_ms``, ``predicted_ms``), a bere jen volání s alespoň 256 tokeny
promptu, resp. 32 generovanými tokeny.

Spotřeba
--------

.. code-block:: bash

   sudo mcprack llm usage --month 2026-12 --group-by user --usd-czk 21.5

- ``GET /api/v1/me/llm/usage?month=2026-12&group_by=model`` — vlastní spotřeba
  (scope ``profile:read`` nebo ``llm:access``),
- ``GET /api/v1/admin/llm/usage?month=2026-12&group_by=user&usd_czk=21.5`` —
  všichni uživatelé (podklad k fakturaci),
- ``group_by``: ``user``, ``model``, ``client``, ``day``, ``month``, ``backend``
  (``user`` a ``backend`` jen pro správce);
  ``from``/``to`` (``to`` je výlučné) místo ``month``.

Každý uživatel vidí svou spotřebu (volání, tokeny, cenu v USD za měsíc,
seskupenou podle modelu, klienta nebo dne) na stránce ``/account/usage``
(postranní panel *Spotřeba LLM*). Agenti ji přečtou nástrojem management MCP
``mcprack_get_llm_usage`` (správci také ``mcprack_admin_get_llm_usage``).
Cena od dodavatele (*upstream*) se uživatelům nezobrazuje.

Volání webového chatu se do ledgeru zapisují vždy s klientem ``web-chat``,
i bez gateway (pak s cenou ``CHAT_PRICE_*``).

Správa ceníku přes REST API: ``GET``/``POST /api/v1/admin/llm/models``,
``PUT``/``PATCH``/``DELETE /api/v1/admin/llm/models/<alias>``.

Účtování generování obrázků a videí
-----------------------------------

Nastavíte-li u serveru **Cenu za sekundu GPU (USD)** (Správa → Servery →
úprava, nebo ``price_gpu_second`` přes ``PUT /api/v1/admin/servers/<id>``),
účtuje se generování podle doby běhu úlohy. Dobu musí server hlásit ve
výsledku nástroje, jako to dělá ``mcp-server-invokeai``; ostatní servery
zůstávají zdarma. Položky najdete ve stejných přehledech jako spotřebu LLM,
čas je ve sloupci ``gpu_seconds``.

Každá úloha se účtuje jednou, cenou platnou při zařazení do fronty. Neúspěšné
a zrušené úlohy se neúčtují. Úlohy, jejichž výsledek si nikdo nevyzvedl,
doúčtuje ``mcprack billing settle`` (jednotka
``mcprack.billing-settle.timer``). Kdo si v soukromé instanci nasměruje server
na vlastní InvokeAI, platí i tam.
