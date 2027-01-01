Webový chat
===========

Když administrátor nastaví doporučené LLM (``RECOMMENDED_LLM_BASE_URL`` +
``RECOMMENDED_LLM_MODEL``, viz :doc:`../clients/sync-cline`), objeví se
v navigaci **Chat**. Je to jednoduchá obdoba Cline CLI v prohlížeči: mluvíte
s LLM a LLM může jako nástroje používat MCP servery, které jste si
v mcpracku vybrali.

Jak funguje
-----------

- Nástroji jsou vaše **vybrané** MCP servery, dostupné přes váš agregovaný
  endpoint — platí stejný výběr, oprávnění i přihlašovací údaje jako
  v jakémkoli MCP klientovi.
- Každé volání nástroje se zobrazí i s argumenty. Spustí se až po kliknutí na
  **Spustit**; **Zamítnout** dá modelu vědět, že jste ho odmítli. Nástroje,
  které se hlásí jako jen pro čtení, lze schvalovat automaticky: zaškrtněte
  *Automaticky schvalovat nástroje jen pro čtení*.
- Konverzace zůstává v záložce prohlížeče, dokud neklepnete na **Uložit chat**.
  mcprack jinak ukládá jen auditní záznam o každém provedeném nástroji (a vaše
  trvalá schválení nástrojů).
- Na samotném serveru mcpracku se nic nespouští: žádný shell ani soubory.
  Pro práci se soubory si vyberte filesystem MCP server.
- *Nový chat* začne znovu.

Servery a skupiny
-----------------

- Ikony pod chatem jsou servery, které jste si předplatili. Po ověření seznamu
  nástrojů zezelenají, oranžoví nebo zčervenají. Klepnutím na ikonu server
  v této záložce vynecháte (druhým klepnutím vrátíte) – uvolní se místo
  v malém kontextovém okně; tooltip říká, zhruba kolik tokenů jeho nástroje
  zabírají. Ctrl+klepnutí otevře stránku serveru.
- **Skupinu serverů** (pojmenovaná sada serverů, úprava v *Servery → Skupiny*)
  lze zvolit při startu chatu. Přepnutí skupiny konverzaci zkomprimuje a nástroje
  nové skupiny načte do prázdného kontextu. Skupinu omezují vaše oprávnění,
  ne předplatné.
- Každá skupina je také samostatný MCP endpoint pro jiné agenty:
  ``/proxy/mcp/aggregate/p/<id skupiny>`` (viz :doc:`connect-other-clients`).

Vyzkoušení serveru z jeho stránky
---------------------------------

- Stránka serveru vypisuje skupiny serverů, které ho obsahují (pokud server
  neodebíráte, jsou označené *Neaktivní*), a tlačítkem **Vytvořit skupinu** z
  něj založíte novou soukromou skupinu.
- Je-li k dispozici lokální LLM a server odebíráte, **Nový testovací chat**
  otevře chat s tímto modelem a jen s tímto serverem a pošle diagnostický
  prompt. Volání nástroje schvalte jako obvykle.
- Pod konečnou odpovědí chat sám napíše **Ověřeno**, pokud některý nástroj
  serveru opravdu vrátil výsledek, jinak **Neověřeno**, ať model tvrdí cokoli.

Kontext, cena a příkazy
-----------------------

- Pod polem pro zprávu chat ukazuje tokeny spotřebované konverzací a, je-li
  známa cena, její náklady. S LLM gateway se použije cena modelu, který
  odpověděl (:doc:`llm-gateway`).
- Nevejdou-li se definice nástrojů do kontextového okna malého modelu, chat
  nejprve zkrátí jejich popisy a pak nechá model podle názvů vybrat servery,
  které zpráva potřebuje; pro daný tah se pošlou jen jejich nástroje.
- ``/compact`` (nebo tlačítko *Compact*) nahradí konverzaci shrnutím od LLM,
  ``/clear`` začne nový chat, ``/help`` vypíše příkazy.
- Je-li dostupných více modelů, v hlavičce se objeví výběr modelu (a u modelů,
  které to umí, volba úsilí uvažování nebo přepínač myšlení).

Soubory, uložené chaty a export
-------------------------------

- Přílohy a soubory vytvořené nástroji drží mcprack soukromě jako *artefakty*;
  model se na ně odkazuje přes ``artifact_id`` a nástroji mcprack předá lokální
  cestu nebo krátce platné podepsané URL, takže intranetový MCP server nemusí
  být z prohlížeče dosažitelný. Obrázky vrácené nástroji se zobrazí přímo.
- Každý uživatel má kvótu úložiště (výchozí 256 MiB); ukazatel vedle ukazatele
  kontextu ji zobrazuje. Soubory neuloženého chatu vyprší po 24 hodinách.
- **Uložit chat** zachová konverzaci i soubory soukromě; uložené chaty lze znovu
  otevřít, v nich pokračovat a mazat je, po dalších tazích se ukládají samy.
- **Stáhnout Markdown / HTML / JSON** exportuje aktuální konverzaci bez nahrání
  na server. HTML soubor je samostatný a funguje offline.

Administrátor
-------------

- Chat je **ve výchozím stavu povolen všem uživatelům**, takže je připraven,
  jakmile je nastavené funkční LLM.
- Uživateli ho odeberete nebo vrátíte v Admin → Uživatelé → upravit →
  *Smí používat chat*, nebo přes REST API
  ``PUT /api/v1/admin/users/<id>`` s ``{"chat_allowed": false}``.
- ``CHAT_ENABLED=false`` v ``/etc/mcprack/env`` chat skryje všem.
- Volitelně: ``CHAT_SYSTEM_PROMPT``, ``CHAT_LLM_TIMEOUT`` (100 s),
  ``CHAT_TOOL_TIMEOUT`` (90 s), ``CHAT_RATE_LIMIT`` (60/min),
  ``CHAT_TOOL_RATE_LIMIT`` (120/min).
- Soubory: ``CHAT_ARTIFACT_DIR``, ``CHAT_ARTIFACT_MAX_BYTES`` (16 MiB),
  ``CHAT_ARTIFACT_TTL_SECONDS`` (86400), ``CHAT_ARTIFACT_DEFAULT_QUOTA_BYTES``
  (256 MiB). Kvótu uživatele (MB, ``0`` = bez souborů) nastavíte v Admin →
  Uživatelé → upravit. Uložený chat uživatele smaže administrátor tam nebo přes
  ``DELETE /api/v1/admin/users/<id>/chats/<chat_id>``.
- Kontext: ``CHAT_TOOLS_LIST_TIMEOUT`` (30 s), ``CHAT_TOOLS_LIST_CONCURRENCY``
  (3), ``CHAT_TOOLS_CONTEXT_SHARE`` (0,5).
- Cena bez gateway: ``CHAT_PRICE_INPUT_PER_MTOK``, ``CHAT_PRICE_OUTPUT_PER_MTOK``,
  ``CHAT_CREDIT_UNIT``.
- Volba uvažování bez gateway: ``RECOMMENDED_LLM_REASONING_EFFORTS``
  (např. ``low,medium,high``), ``RECOMMENDED_LLM_THINKING_TOGGLE=true``.
