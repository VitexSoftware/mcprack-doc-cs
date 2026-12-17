MCP servery s doprovodným balíčkem pro mcprack
==============================================

Tyto MCP servery jsou zabalené jako balíčky Debianu **spolu s doprovodným
balíčkem**, který je zaregistruje v místním katalogu mcpracku. Nainstalujte
doprovodný balíček a server se objeví v katalogu; odeberte ho a položka zmizí
(:doc:`companion-packages`).

.. list-table::
   :header-rows: 1
   :widths: 24 26 50

   * - Balíček serveru
     - Doprovodný balíček
     - Co propojuje
   * - :doc:`mcp-server-abraflexi <abraflexi>`
     - ``mcprack-mcp-server-abraflexi``
     - ERP AbraFlexi (74 nástrojů)
   * - :doc:`mcp-server-adb <adb>`
     - ``mcprack-mcp-server-adb``
     - Ovládání telefonu s Androidem přes ADB
   * - :doc:`mcp-server-cc-token-saver <cc-token-saver>`
     - ``mcprack-mcp-server-cc-token-saver``
     - Delegování na lokální LLM (9 nástrojů)
   * - :doc:`mcp-server-cnb-cache <cnb-cache>`
     - ``mcprack-mcp-server-cnb-cache``
     - Kurzy České národní banky přes cnb-cache (jen čtení)
   * - :doc:`mcp-server-coinbase <coinbase>`
     - ``mcprack-mcp-server-coinbase``
     - Coinbase Advanced Trade API
   * - :doc:`mcp-server-datovka <datovka>`
     - ``mcprack-mcp-server-datovka``
     - Datové schránky ISDS (10 nástrojů)
   * - :doc:`mcp-server-email <email>`
     - ``mcprack-mcp-server-email``
     - E-mail přes IMAP/SMTP
   * - :doc:`mcp-server-facebook <facebook>`
     - ``mcprack-mcp-server-facebook``
     - Příspěvky a komentáře facebookové stránky (40 nástrojů)
   * - :doc:`mcp-server-filesystem <filesystem>`
     - ``mcprack-mcp-server-filesystem``
     - Operace se souborovým systémem Linuxu (10 nástrojů)
   * - :doc:`mcp-server-googleoffice <googleoffice>`
     - ``mcprack-mcp-server-googleoffice``
     - Google Workspace
   * - :doc:`mcp-server-grafana <grafana>`
     - ``mcprack-mcp-server-grafana``
     - Dashboardy, dotazy a upozorňování v Grafaně
   * - :doc:`mcp-server-graylog <graylog>`
     - ``mcprack-mcp-server-graylog``
     - Správa logů Graylog (most k vestavěnému MCP, nebo 5 nástrojů REST jen pro čtení)
   * - :doc:`mcp-server-groupoffice <groupoffice>`
     - ``mcprack-mcp-server-groupoffice``
     - Groupware GroupOffice (82 nástrojů)
   * - :doc:`mcp-server-invokeai <invokeai>`
     - ``mcprack-mcp-server-invokeai``
     - Generování obrázků v InvokeAI (5 nástrojů)
   * - :doc:`mcp-server-ipex <ipex>`
     - ``mcprack-mcp-server-ipex``
     - IPEX B2B API pro VoIP a mobilní služby
   * - :doc:`mcp-server-librenms <librenms>`
     - ``mcprack-mcp-server-librenms``
     - Monitoring sítě LibreNMS (113 nástrojů)
   * - :doc:`mcp-server-linkedin <linkedin>`
     - ``mcprack-mcp-server-linkedin``
     - LinkedIn přes relaci v prohlížeči
   * - :doc:`mcp-server-magento <magento>`
     - ``mcprack-mcp-server-magento``
     - Dotazy nad obchodem Magento 2 (14 nástrojů)
   * - :doc:`mcp-server-mastodon <mastodon>`
     - ``mcprack-mcp-server-mastodon``
     - Sociální síť Mastodon (54 nástrojů)
   * - :doc:`mcp-server-ms-365 <ms-365>`
     - ``mcprack-mcp-server-ms-365``
     - Pošta, kalendář a úkoly Microsoft 365
   * - :doc:`mcp-server-multiflexi <multiflexi>`
     - ``mcprack-mcp-server-multiflexi``
     - Automatizační platforma MultiFlexi
   * - :doc:`mcp-server-netbox <netbox>`
     - ``mcprack-mcp-server-netbox``
     - Data o infrastruktuře z NetBoxu (jen čtení)
   * - :doc:`mcp-server-nextcloud <nextcloud>`
     - ``mcprack-mcp-server-nextcloud``
     - Groupware Nextcloud
   * - :doc:`mcp-server-ollama <ollama>`
     - ``mcprack-mcp-server-ollama``
     - Lokální modely Ollama jako nástroje
   * - :doc:`mcp-server-patreon <patreon>`
     - ``mcprack-mcp-server-patreon``
     - Data tvůrce na Patreonu
   * - :doc:`mcp-server-pohoda <pohoda>`
     - ``mcprack-mcp-server-pohoda``
     - Stormware Pohoda přes mServer
   * - :doc:`mcp-server-raynet <raynet>`
     - ``mcprack-mcp-server-raynet``
     - CRM Raynet (59 nástrojů)
   * - :doc:`mcp-server-redmine <redmine>`
     - ``mcprack-mcp-server-redmine``
     - Řízení projektů v Redmine (79 nástrojů)
   * - :doc:`mcp-server-relate <relate>`
     - ``mcprack-mcp-server-relate``
     - Grafová databáze Relate s jazykem Cypher
   * - :doc:`mcp-server-semaphore <semaphore>`
     - ``mcprack-mcp-server-semaphore``
     - Semaphore UI (automatizace Ansible; 37 nástrojů)
   * - :doc:`mcp-server-snipeit <snipeit>`
     - ``mcprack-mcp-server-snipeit``
     - Evidence majetku Snipe-IT (~40 nástrojů)
   * - :doc:`mcp-server-subreg <subreg>`
     - ``mcprack-mcp-server-subreg``
     - Registrátor domén Subreg.cz (21 nástrojů)
   * - :doc:`mcp-server-twitter <twitter>`
     - ``mcprack-mcp-server-twitter``
     - API v2 sítě X (Twitter) (24 nástrojů)
   * - :doc:`mcp-server-wakatime <wakatime>`
     - ``mcprack-mcp-server-wakatime``
     - Souhrny z WakaTime (2 nástroje)
   * - :doc:`mcp-server-warden <warden>`
     - ``mcprack-mcp-server-warden``
     - Trezor Vaultwarden/Bitwarden
   * - :doc:`mcp-server-wazuh <wazuh>`
     - ``mcprack-mcp-server-wazuh``
     - Bezpečnostní monitoring Wazuh 5 (12 nástrojů)
   * - :doc:`mcp-server-webdriver <webdriver>`
     - ``mcprack-mcp-server-webdriver``
     - Automatizace prohlížeče Firefox (43 nástrojů)
   * - :doc:`mcp-server-zabbix <zabbix>`
     - ``mcprack-mcp-server-zabbix``
     - Monitoring Zabbix (3 nástroje)

Počty nástrojů odpovídají současnému zdrojovému kódu. Každý server v tomto
seznamu je **ve výchozím stavu jen pro čtení**: než začne fungovat nástroj, který
něco mění, musí být proměnná ``READ_ONLY``, ``*_READONLY`` nebo podobná nastavena
na ``false``. Prázdná nebo nenastavená hodnota ponechává režim jen pro čtení.
Nechte to tak, dokud uživatel zápis opravdu nepotřebuje, a dávejte přednost
*přepsání přihlašovacích údajů po uživatelích* před sdíleným účtem s právem
zápisu.

Instalace serveru a jeho registrace
-----------------------------------

.. code-block:: bash

   sudo apt install mcprack-mcp-server-mastodon     # pulls in mcp-server-mastodon
   sudo mcprack server show mcp-server-mastodon
   sudo mcprack server edit mcp-server-mastodon \
       --set-env MASTODON_INSTANCE=https://mastodon.social \
       --add-secret-key MASTODON_ACCESS_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-mastodon MASTODON_ACCESS_TOKEN

Registrace obsahuje jen příkaz; **přihlašovací údaje její součástí nejsou**.
Nastavte je podle stránky příslušného serveru.

Ostatní MCP servery
-------------------

Jakýkoli MCP server lze zaregistrovat ručně (:doc:`../howto/register-server`) bez
doprovodného balíčku. Doprovodný balíček se vyplatí vytvořit, když server balíte
pro Debian sami (:doc:`../development/packaging-mcp-servers`).
