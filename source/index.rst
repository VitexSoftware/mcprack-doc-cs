.. title:: Dokumentace mcprack

Vítejte v dokumentaci mcprack!
==============================

.. image:: _static/project-logo.svg
   :alt: logo mcprack
   :align: center
   :width: 96px

.. image:: _static/images/caterpillar-hero.png
   :alt: maskot mcprack: housenka s mečem
   :align: center
   :width: 480px

**mcprack** je MCP a LLM brána, katalog a portál pro konfiguraci klientů `MCP
<https://modelcontextprotocol.io/>`_ (Model Context Protocol) serverů.
Administrátor zaregistruje MCP servery jednou; každý uživatel dostane jednu
agregovanou MCP URL pro servery, které smí odebírat, a hotovou konfiguraci pro
Cline, Claude Desktop, Claude Code, Cursor, VS Code nebo Hermes. Uživatelé si mohou prohlížet
všechny registrované servery a žádat administrátora o přístup. Klienti nikdy
nespouštějí lokální proces a nikdy nevidí přihlašovací údaje backendu: komunikují
s per-uživatelským kompozičním endpointem FastMCP na serveru mcprack.

**Verze 1.10 a 1.11** přidávají pojmenované skupiny serverů a agregované presety
(každý preset je samostatný agregovaný endpoint), webový chat se schvalováním
volání nástrojů a LLM bránu kompatibilní s OpenAI (``/llm/v1``) s osobními klíči,
oprávněními k modelům a evidencí spotřeby a nákladů. Mezi generované konfigurace
klientů přibyly Cline a Hermes.

**Verze 1.9** přidává ověřený MCP endpoint pro správu pomocí AI agentů. Agent může
spravovat odběry a osobní konfiguraci serverů přihlášeného uživatele;
administrátoři navíc dostanou nástroje pro katalog, uživatele a přístupy. Verze
staví na per-uživatelském kompozičním endpointu FastMCP a agregovaných
konfiguracích klientů, s volitelným režimem jedné URL na server
(``?mode=servers`` / ``--per-server``), žádostmi o odběr serveru a samostatnou
stránkou pro procházení katalogu. Obsahuje také dvoufaktorové ověření (povinné
pro administrátory), čerstvé opětovné ověření u nebezpečných akcí administrátora,
zrcadlo auditu odhalující manipulaci, politiky příkazů a URL, roztříděnou
diagnostiku při startu, ``mcprack user config verify`` a formát konfigurace pro
Claude Code bez tajemství.

Hlavní funkce
-------------

- **Jeden katalog, mnoho klientů**: generovaná konfigurace pro Claude Desktop,
  Claude Code, Cursor a VS Code / GitHub Copilot.
- **Jeden agregovaný endpoint**: per-uživatelská kompozice FastMCP zpřístupní
  nástroje, zdroje a prompty odebíraných serverů pod stálými jmennými prostory.
  Pokud chcete jednu relay URL na každý vybraný server, stáhněte ``?mode=servers``.
- **Přístup po serverech**: uživatelé procházejí registr, žádají o zamítnutý
  přístup a z karty povoleného serveru si mohou zkopírovat jeho relay URL.
  Administrátoři smějí používat každý zapnutý server, pokud jim není výslovně
  zakázán.
- **Přihlašovací údaje zůstávají na serveru**: sdílené údaje jsou ve Vaultwardenu
  nebo v šifrovaném lokálním úložišti a doplňují se až při příchodu požadavku.
  Uživatelé si mohou jednotlivé hodnoty přepsat pro sebe.
- **Řízení přístupu**: oprávnění uživatelů k serverům, šablony konfigurace,
  osobní API tokeny s rozsahy, volitelný MCP OAuth pro klienty jako Claude.
- **Webový chat a LLM brána**: v prohlížeči mluvte s nastaveným modelem a svými
  servery jako nástroji (viz :doc:`howto/web-chat`), nebo na bránu kompatibilní
  s OpenAI namiřte libovolného agenta pomocí osobního klíče (viz
  :doc:`howto/llm-gateway`).
- **Terminálová aplikace**: :doc:`clients/mcprack-tui` ovládá instanci
  z klávesnice, chatuje s modely a MCP nástroji, porovnává modely a spouští AI
  agenty.
- **Správa AI agentem**: volitelný katalogový server ``mcprack-management``
  zpřístupní samoobslužné i administrátorské operace v agregovaném endpointu
  uživatele, v mezích role účtu.
- **Zabezpečení pro otevřený internet**: LDAP nebo lokální účty, dvoufaktorové
  ověření, omezení pokusů o přihlášení, CSRF a odvolání relací, politika cílů
  příkazů a URL, auditní záznam se zrcadlem podepsaným HMAC.
- **Soulad s předpisy**: zdokumentované osobní údaje a doby uchování pro GDPR,
  postup pro SBOM a poznámky k aktu o kybernetické odolnosti (CRA).
- **Provoz**: debianní balíčky, jednotka systemd, Apache vhost, monitorovací
  endpoint pro Zabbix, OpenTelemetry, kolekce pro Ansible.

Související projekty
--------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Projekt
     - Účel
   * - `mcprack <https://github.com/VitexSoftware/mcprack>`_
     - Webová aplikace, REST API a příkaz ``mcprack``
   * - `mcprack-client <https://github.com/VitexSoftware/mcprack-client>`_
     - Sdílená knihovna synchronizačních nástrojů
   * - `mcprack-sync-cline <https://github.com/VitexSoftware/mcprack-sync-cline>`_,
       `mcprack-sync-claude <https://github.com/VitexSoftware/mcprack-sync-claude>`_,
       `-cursor <https://github.com/VitexSoftware/mcprack-sync-cursor>`_,
       `-vscode <https://github.com/VitexSoftware/mcprack-sync-vscode>`_,
       `-hermes <https://github.com/VitexSoftware/mcprack-sync-hermes>`_,
       `-omp <https://github.com/VitexSoftware/mcprack-sync-omp>`_,
       `-codex <https://github.com/VitexSoftware/mcprack-sync-codex>`_
     - Udržují MCP konfiguraci klienta v souladu s mcprackem
   * - `mcprack-tui <https://github.com/VitexSoftware/mcprack-tui>`_
     - Terminálová aplikace pro správu instance mcprack
   * - `mcprack-ansible-collection <https://github.com/VitexSoftware/mcprack-ansible-collection>`_
     - Kolekce pro Ansible ``vitexsoftware.mcprack``
   * - ``mcp-server-*``
     - MCP servery s doprovodným balíčkem ``mcprack-mcp-server-*`` —
       viz :doc:`servers/index`

Začínáme
--------

1. :doc:`quickstart` — běžící instance a první server za deset minut
2. :doc:`install` — instalace, soubory, které mcprack používá, aktualizace
3. :doc:`clients/sync-cline` — připojení doporučeného agenta Cline CLI s lokálním LLM
4. :doc:`howto/connect-claude-code` — připojení Claude Code
5. :doc:`howto/manage-with-ai-agent` — správa mcpracku pomocí AI agenta

Obsah
-----

.. toctree::
   :maxdepth: 2
   :caption: Začínáme

   what-is-mcprack
   quickstart
   install

.. toctree::
   :maxdepth: 2
   :caption: Základní pojmy

   concepts/architecture
   concepts/relay-and-tokens
   concepts/access-control
   concepts/credentials
   concepts/audit
   concepts/comparison-open-webui
   concepts/comparison-hermes-agent

.. toctree::
   :maxdepth: 2
   :caption: Návody

   howto/register-server
   howto/grant-access
   howto/multiple-instances
   howto/connect-claude-code
   howto/connect-other-clients
   howto/connect-multiflexi-llm
   howto/web-chat
   howto/llm-gateway
   howto/training-mode
   howto/skills
   howto/enable-oauth
   howto/manage-with-ai-agent
   howto/verify-config
   howto/change-listen-address
   howto/rotate-secret-key
   howto/monitoring

.. toctree::
   :maxdepth: 2
   :caption: Zabezpečení

   security/overview
   security/authentication
   security/two-factor
   security/reauthentication
   security/policies
   security/audit-mirror
   security/internet-checklist

.. toctree::
   :maxdepth: 2
   :caption: Soulad s předpisy

   compliance/gdpr
   compliance/sbom
   compliance/cra

.. toctree::
   :maxdepth: 2
   :caption: Klientské nástroje

   clients/mcprack-client
   clients/sync-cline
   clients/sync-claude
   clients/sync-cursor
   clients/sync-vscode
   clients/sync-codex
   clients/sync-hermes
   clients/sync-omp
   clients/mcprack-tui

.. toctree::
   :maxdepth: 2
   :caption: Automatizace

   ansible/collection

.. toctree::
   :maxdepth: 2
   :caption: MCP servery s doprovodným balíčkem

   servers/index
   servers/companion-packages
   servers/abraflexi
   servers/adb
   servers/cc-token-saver
   servers/cnb-cache
   servers/coinbase
   servers/datovka
   servers/email
   servers/facebook
   servers/filesystem
   servers/googleoffice
   servers/grafana
   servers/graylog
   servers/groupoffice
   servers/invokeai
   servers/ipex
   servers/librenms
   servers/linkedin
   servers/magento
   servers/mastodon
   servers/ms-365
   servers/multiflexi
   servers/netbox
   servers/nextcloud
   servers/ollama
   servers/patreon
   servers/pohoda
   servers/raynet
   servers/redmine
   servers/relate
   servers/semaphore
   servers/snipeit
   servers/subreg
   servers/twitter
   servers/wakatime
   servers/warden
   servers/wazuh
   servers/webdriver
   servers/zabbix

.. toctree::
   :maxdepth: 2
   :caption: Reference

   reference/configuration
   reference/cli
   reference/rest-api
   reference/client-formats
   reference/troubleshooting

.. toctree::
   :maxdepth: 2
   :caption: Vývoj

   development/packaging-mcp-servers
   development/contributing
