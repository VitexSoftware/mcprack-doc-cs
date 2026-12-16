Srovnání s Open WebUI
=====================

`Open WebUI <https://openwebui.com/>`_ je samostatně provozovaná **chatovací
platforma**: webové rozhraní pro koncové uživatele s modely, znalostními bázemi
(RAG) a nástroji, která se k MCP serverům připojuje jako klient. **mcprack** je
**MCP a LLM brána s katalogem**: obsluhuje agenty a vývojová prostředí (Cline,
Claude Code, Cursor, VS Code, Hermes) a webový chat je jen jedním z jejích
klientů. Oba produkty se překrývají v chatu, LLM bráně, řízení přístupu a práci
s MCP, ale vycházejí z opačných stran.

Porovnání odpovídá stavu v prosinci 2026 (Open WebUI v0.13.4).

Srovnávací tabulka
------------------

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Oblast
     - mcprack
     - Open WebUI
   * - Hlavní účel
     - Centrální brána k MCP serverům a modelům pro různé klienty
     - Chat s modely pro koncové uživatele
   * - Licence
     - MIT (schválená OSI)
     - Open WebUI License. Kód do v0.6.5 je pod BSD-3-Clause; od v0.6.6 nelze
       odstranit značku Open WebUI, pokud nasazení nemá nejvýše 50 uživatelů za
       30 dní, písemné svolení nebo enterprise licenci. Nejde o licenci
       schválenou OSI.
   * - Nasazení
     - Balíčky ``.deb``, systemd, Apache, Ansible kolekce; také pip
     - Docker (doporučeno), pip, Helm pro Kubernetes
   * - Transporty MCP
     - stdio i síťové servery; stdio proces se spouští na vyžádání zvlášť pro
       každou dvojici (uživatel, server) a je dostupný přes HTTP
     - Nativně jen Streamable HTTP; stdio a SSE servery přes samostatnou proxy
       ``mcpo`` jako OpenAPI nástroje
   * - Agregace
     - Jedna agregovaná URL na uživatele, navíc pojmenované presety
     - Jednotlivá připojení, která přidává administrátor
   * - Přihlašovací údaje backendů
     - Vaultwarden nebo šifrované úložiště, vlastní údaje uživatele, doplnění až
       při spuštění
     - Nastavení na připojení (hlavička, Bearer, OAuth), zástupné hodnoty typu
       ``{{USER_ID}}``
   * - Řízení přístupu k nástrojům
     - Oprávnění uživatele k serveru, skupiny serverů, žádosti o přístup,
       politiky příkazů a URL
     - Oprávnění k nástrojům a modelům pro uživatele a skupiny, filtr názvů
       funkcí
   * - Schvalování volání v chatu
     - Spustit nebo Odmítnout; trvalé schválení je vázané na otisk nástroje;
       nástroje s ``destructiveHint`` trvale schválit nelze
     - Volitelné schválení jednotlivých volání
   * - Externí klienti
     - Generované konfigurace bez tajemství a nástroje ``mcprack-sync-*``
     - Vlastní API kompatibilní s OpenAI (``/api/v1/chat/completions``), jeden
       klíč na účet
   * - LLM brána
     - ``/llm/v1``, osobní klíče, oprávnění k modelům, evidence tokenů
       **i cen**, volitelně OpenRouter s přirážkou
     - Připojení Ollama a API kompatibilních s OpenAI, přehled tokenů po
       uživatelích a modelech; peněžní náklady nesleduje
   * - Ověření uživatelů
     - Lokální účty, LDAP/AD, TOTP, MCP OAuth (DCR, PKCE)
     - OAuth/OIDC, LDAP, SCIM 2.0, ověření hlavičkou z reverzní proxy
   * - Audit a sledování
     - Auditní záznam se zrcadlem podepsaným HMAC, OpenTelemetry, Zabbix
     - Volitelný auditní záznam (``AUDIT_LOG_LEVEL``), OpenTelemetry
   * - RAG a znalostní báze
     - Nemá; lze doplnit MCP serverem
     - Vestavěné
   * - Komunita a zralost chatu
     - Malý projekt, jednoduchý chat
     - Velká komunita, propracované uživatelské rozhraní

Kde je silnější Open WebUI
--------------------------

- **Chat jako hlavní produkt**: propracované rozhraní, práce s modely a
  rozšíření psaná v Pythonu (Tools, Functions, Pipelines).
- **Znalostní báze a RAG** bez dalších komponent.
- **Napojení na podnikovou identitu**: OIDC a SCIM.
- **Komunita a ekosystém** hotových rozšíření.
- **Rychlý start** jedním Docker kontejnerem.

Kde je silnější mcprack
-----------------------

- **Brána pro agenty a IDE**, ne jen pro chat: každý uživatel dostane jednu MCP
  URL a hotovou konfiguraci pro svého klienta.
- **stdio servery bez další proxy**, s oddělenou instancí pro každého uživatele.
- **Přihlašovací údaje neopouštějí server** a mohou být pro každého uživatele
  jiné (:doc:`credentials`).
- **Evidence nákladů** za modely, nejen počtů tokenů (:doc:`../howto/llm-gateway`).
- **Audit odhalující manipulaci** (:doc:`../security/audit-mirror`).
- **Licence MIT** bez omezení týkajícího se značky.
- **Provoz na Debianu** s balíčky a Ansible a dokumentace k GDPR a CRA.

Jak se vymezit
--------------

mcprack je vrstva **pod klienty**, Open WebUI je jeden z možných klientů. Kde
uživatelé hlavně chatují a potřebují RAG, je vhodnější Open WebUI. Kde jde o
řízený přístup agentů k firemním systémům, je vhodnější mcprack. Produkty se
nevylučují: agregovaný endpoint mcprack používá Streamable HTTP, které Open WebUI
podporuje nativně. Toto propojení jsme zatím neověřili v provozu.

Vlastní webový chat popisuje :doc:`../howto/web-chat`.

Zdroje
------

Údaje o Open WebUI vycházejí z veřejné dokumentace, ne z vlastního testování:

- `Licence <https://docs.openwebui.com/license>`_
- `Podpora MCP <https://docs.openwebui.com/features/tools/mcp>`_
- `Ověřování a přístup <https://docs.openwebui.com/features/authentication-access/>`_
- `API klíče <https://docs.openwebui.com/features/authentication-access/api-keys>`_
- `Analytika spotřeby <https://docs.openwebui.com/features/analytics/>`_
- `Zabezpečení a auditní záznam <https://docs.openwebui.com/getting-started/advanced-topics/hardening>`_
- `Instalace <https://docs.openwebui.com/getting-started/quick-start>`_
