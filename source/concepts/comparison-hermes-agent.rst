Srovnání s Hermes Agent
=======================

`Hermes Agent <https://hermesagent.com/>`_ je open-source **autonomní AI agent**
od Nous Research: osobní agent s učicí smyčkou (paměť, dovednosti),
terminálovým rozhraním, desktopovou aplikací a bránou do více než dvaceti
komunikačních platforem. **mcprack** je **MCP a LLM brána s katalogem** pro
organizace: sám neuvažuje ani nejedná, dává agentům a vývojářům řízený přístup
k MCP serverům a modelům.

Oba produkty si nekonkurují; leží v různých vrstvách. Hermes Agent je klient,
který rozhoduje, co udělat, mcprack je infrastruktura pod ním, která rozhoduje,
kam klient smí dosáhnout.

Srovnání odpovídá stavu v prosinci 2026 (mcprack 1.11, Hermes Agent v0.19.0).

Srovnávací tabulka
------------------

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Oblast
     - mcprack
     - Hermes Agent
   * - Hlavní účel
     - Centrální MCP a LLM brána, katalog serverů a portál klientských
       konfigurací pro organizaci
     - Univerzální autonomní agent, který pracuje pro jednoho člověka
   * - Kategorie
     - Infrastruktura a řídicí vrstva; nasazuje ji administrátor
     - Agent a klient; uživatel si jej instaluje na notebook, VPS nebo
       serverless infrastrukturu
   * - Licence
     - MIT (schválená OSI)
     - MIT (schválená OSI)
   * - Implementace
     - Python (Flask, SQLAlchemy, FastMCP), balíček ``.deb``, pip
     - Python (``hermes-agent`` na PyPI, Python 3.11 až 3.13), instalační
       skript, desktopová aplikace
   * - Nasazení
     - Balíček pro Debian/Ubuntu se systemd a Apache, Ansible kolekce;
       intranet nebo internet
     - CLI nebo desktopová aplikace na pracovní stanici, VPS, GPU clusteru
       nebo serverless backendu (Modal, Daytona); terminálové backendy zahrnují
       i Docker, SSH a Vercel Sandbox
   * - Uživatelé
     - Více uživatelů a týmů s oprávněními pro každého uživatele, skupinami
       a žádostmi o přístup
     - Jeden člověk na agenta; více pojmenovaných agentů a subagentů sdílí
       jeho nastavení, neexistuje řízení přístupu po uživatelích
   * - Role v MCP
     - Brána a katalog: zprostředkovává MCP servery (stdio i HTTP), jeden
       agregovaný endpoint na uživatele, proxy procesy pro každého uživatele
     - MCP klient: připojuje se k stdio i HTTP serverům, objevuje jejich
       nástroje a registruje je jako ``mcp_<server>_<tool>``
   * - Konfigurace MCP
     - Generuje konfigurace bez tajemství pro Cline, Claude Code/Desktop,
       Cursor, VS Code/Copilot a Hermes Agent; synchronizační nástroje je
       udržují aktuální
     - Čte vlastní ``~/.hermes/config.yaml``; filtry include/exclude pro
       jednotlivé servery a ověření přes OAuth nebo token Bearer
   * - Přihlašovací údaje
     - Administrátor je uloží jednou do Vaultwardenu nebo šifrovaného
       místního úložiště, doplňují se až při požadavku a nikdy nejsou
       součástí klientské konfigurace; uživatel může mít vlastní údaje
     - Proměnné prostředí v ``~/.hermes/.env`` nebo v konfiguraci, se
       filtrováním zděděného prostředí pro stdio servery
   * - Přístup k modelům
     - OpenAI kompatibilní brána ``/llm/v1`` s osobními klíči, oprávněními
       k modelům pro každého uživatele, evidencí spotřeby a nákladů,
       volitelně OpenRouter s přirážkou, webový chat se schvalováním nástrojů
     - Připojuje se přímo k Nous Portal, OpenRouteru, OpenAI nebo libovolnému
       kompatibilnímu endpointu; ``hermes model`` přepíná model, centrální
       brána ani evidence nákladů neexistuje
   * - Paměť a učení
     - Žádná; o konverzaci si nic nepamatuje
     - Paměť spravovaná agentem, autonomní vytváření a zlepšování dovedností,
       hledání napříč relacemi, modelování uživatele
   * - Nástroje
     - Co nabídne katalog MCP serverů, navíc vestavěný správcovský MCP server
       pro agenty
     - Více než 60 vestavěných nástrojů, přenosné dovednosti
       (agentskills.io), MCP servery, subagenti, programové volání nástrojů
   * - Rozhraní
     - Webové rozhraní, REST API, CLI ``mcprack``, webový chat
     - Terminálové rozhraní, desktopová aplikace, více než dvacet
       komunikačních platforem, hlasový režim
   * - Řízení přístupu
     - Oprávnění uživatele k serveru, skupiny serverů, žádosti o přístup,
       politiky příkazů a URL, dvoufázové ověření, API tokeny s rozsahy,
       MCP OAuth
     - Schvalování příkazů a izolace v kontejneru pro vlastní akce agenta;
       žádný víceuživatelský model rolí
   * - Audit a sledovatelnost
     - Auditní záznam se zrcadlem podepsaným HMAC, OpenTelemetry, Zabbix
     - Historie relací a trajektorie pro výzkum a trénink; žádný auditní
       záznam odhalující manipulaci napříč uživateli
   * - Komunita
     - Malý projekt s úzce vymezeným zaměřením
     - Rychle se vyvíjející open-source agent s velkým okruhem uživatelů

Kde je silnější Hermes Agent
----------------------------

- **Samostatné jednání**: plánuje, spouští příkazy, píše kód a dokončuje
  úlohy; mcprack nástroje pouze přenáší.
- **Učení mezi relacemi**: paměť, dovednosti, které se během používání
  zlepšují, a modelování uživatele nemají v mcprack protějšek.
- **Žije tam, kde uživatel**: Telegram, Discord, Slack, WhatsApp, Signal
  a mnoho dalších platforem, navíc hlasový režim.
- **Běží kdekoliv**: serverless backendy, které při nečinnosti usnou, drží
  agenta dostupného levně.
- **Paralelní práce**: subagenti a programové volání nástrojů zkracují
  několika krokové postupy do jediného tahu.
- **Volnost v modelech**: libovolný poskytovatel funguje bez brány mezi nimi.

Kde je silnější mcprack
-----------------------

- **Centrální správa**: jedno místo, kde administrátor registruje servery,
  přiděluje přístup a odnímá jej mnoha uživatelům.
- **Přihlašovací údaje se k klientovi nikdy nedostanou**: tajemství zůstávají
  ve Vaultwardenu nebo šifrovaném úložišti a doplňují se až při spuštění
  backendu (:doc:`credentials`).
- **stdio servery bez další proxy**, s izolovanou instancí pro každou dvojici
  (uživatel, server).
- **Jeden agregovaný endpoint** s namespaced nástroji, zdroji a prompty, navíc
  pojmenované presety a režim jednoho serveru na URL.
- **Řízení přístupu pro organizaci**: LDAP/AD, dvoufázové ověření, nové
  ověření před citlivou akcí, tokeny s rozsahy a MCP OAuth
  (:doc:`access-control`).
- **Auditovatelnost**: append-only auditní záznam se zrcadlem podepsaným HMAC
  (:doc:`../security/audit-mirror`).
- **Evidence nákladů** za modely, nejen počtů tokenů
  (:doc:`../howto/llm-gateway`).
- **Provoz na Debianu** s balíčky, systemd, Apache a Ansible, navíc
  dokumentace k GDPR a CRA.

Jak je používat společně
------------------------

Produkty se doplňují a mcprack už Hermes Agent podporuje jako plnohodnotného
klienta. Na stroji, kde Hermes běží, jej uživatel může nasměrovat na mcprack
místo ručního nastavování každého MCP serveru a každého modelu zvlášť:

- **MCP**: vygenerovaná konfigurace Hermes obsahuje blok ``mcp_servers`` bez
  tajemství pro ``~/.hermes/config.yaml`` s jedním agregovaným URL a hlavičkou
  ``Authorization: Bearer ${MCPRACK_TOKEN}`` načítanou z ``~/.hermes/.env``
  (při zapnutém OAuth se hlavička vynechá a Hermes se ověří přes OAuth).
  Hermes pak přes jedno připojení vidí nástroje všech odebíraných serverů,
  zatímco mcprack vynucuje oprávnění a doplňuje přihlašovací údaje.
- **Modely**: když je LLM brána zapnutá, konfigurace přidá položku
  ``providers.mcprack`` mířící na ``/llm/v1``, takže Hermes objeví modely,
  které mcprack nabízí, a jeho volání se v evidenci spotřeby objeví pod
  ``X-MCPRack-Client: hermes-agent``.

Stručně: Hermes Agent je agent, mcprack je řízená přístupová vrstva k jeho
nástrojům a modelům. Jeden uživatel mimo organizaci mcprack nepotřebuje;
organizace, ve které má více lidí používat agenty proti firemním systémům,
by neměla rozdávat přihlašovací údaje a URL serverů bez něj.

Zdroje
------

Údaje o Hermes Agent vycházejí z veřejné dokumentace, ne z vlastního testování:

- `Dokumentace Hermes Agent <https://hermesagent.com/docs>`_
- `MCP v Hermes Agent <https://hermesagent.com/docs/user-guide/features/mcp>`_
- `Hermes Agent na GitHubu <https://github.com/NousResearch/hermes-agent>`_
- `hermes-agent na PyPI <https://pypi.org/project/hermes-agent/>`_
