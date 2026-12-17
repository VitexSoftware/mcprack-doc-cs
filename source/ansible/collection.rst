Ansible kolekce
===============

``vitexsoftware.mcprack`` instaluje, nastavuje a spravuje mcprack. Pokrývá pouze
**aplikaci** mcprack: balíček, ``/etc/mcprack/env``, předřazený nginx, lokální
administrátorské účty a položky katalogu. Běhové prostředí jednotlivých MCP
serverů záměrně nespravuje.

Požadavky: cílové stroje s Debianem nebo Ubuntu a kolekce ``community.general``
pro pravidla UFW (vypnete ji pomocí ``mcprack_firewall_enabled: false``).

Role
----

``vitexsoftware.mcprack.app``:

1. přidá apt repozitář VitexSoftware a nainstaluje ``mcprack`` (volitelně i
   lokální server PostgreSQL);
2. do ``/etc/mcprack/env`` doplní nastavení nasazení (``SECRET_KEY`` a URI
   databáze z balíčku se nikdy nepřepisují);
3. volitelně před aplikaci předřadí nginx a otevře pravidla UFW;
4. počká, až ``/health`` odpoví 200;
5. vytvoří nakonfigurované lokální administrátory a jejich vygenerovaná hesla
   uloží do ``credentials/mcprack-admin-<user>.txt`` (přidejte do
   ``.gitignore``);
6. zaregistruje nakonfigurované servery do katalogu.

.. list-table::
   :header-rows: 1
   :widths: 32 20 48

   * - Proměnná
     - Výchozí
     - Účel
   * - ``mcprack_domain``
     - ``mcprack.example.com``
     - Název virtual hostu a host pro kontrolu dostupnosti
   * - ``mcprack_reverse_proxy_enabled``
     - ``true``
     - Předřadit nginx na ``mcprack_http_port``
   * - ``mcprack_firewall_enabled``
     - ``true``
     - Spravovat pravidla UFW
   * - ``mcprack_ufw_allow_from``
     - ``[]``
     - Rozsahy CIDR povolené ve firewallu
   * - ``mcprack_db_type``
     - ``pgsql``
     - Backend pro dbconfig-common
   * - ``mcprack_admin_users``
     - ``[]``
     - Lokální administrátoři k vytvoření
   * - ``mcprack_catalog_servers``
     - ``[]``
     - Položky katalogu k registraci

Tajemství (``mcprack_db_password``, ``mcprack_ldap_bind_password``,
``mcprack_bw_*``) jsou ve výchozím stavu prázdná: dodejte je ze souboru s
proměnnými zašifrovaného pomocí Ansible Vault.

.. code-block:: yaml

   - hosts: mcprack_servers
     become: true
     roles:
       - role: vitexsoftware.mcprack.app
         vars:
           mcprack_domain: mcprack.example.com
           mcprack_ufw_allow_from: ["10.0.0.0/24"]
           mcprack_admin_users: [alice]
           mcprack_catalog_servers:
             - name: netbox
               label: NetBox
               transport: http
               url: "https://netbox.example.com/mcp"
               category: infra

.. note::

   Administrátor vytvořený rolí si musí při prvním přihlášení nastavit
   dvoufaktorové ověření (``MFA_REQUIRED_FOR_ADMINS``). Pokud administrátory
   zakládáte jen pro automatizaci, přidejte ``MFA_REQUIRED_FOR_ADMINS=false`` do
   nastavení prostředí v roli a používejte API tokeny.

Moduly
------

Všechny moduly spouštějí CLI ``mcprack`` na spravovaném uzlu a potřebují
``become: true`` (``/etc/mcprack/env`` má ``root:mcprack 0640``). Viz
``ansible-doc vitexsoftware.mcprack.<name>``.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Modul
     - Obaluje
     - Účel
   * - ``mcprack_server``
     - ``mcprack server ...``
     - Registrace, úprava a odebrání serverů v katalogu
   * - ``mcprack_user``
     - ``mcprack user ...``
     - Vytvoření, úprava a odebrání lokálních uživatelů; příznak administrátora;
       zapnutí/vypnutí; heslo
   * - ``mcprack_user_access``
     - ``mcprack user server allow/deny``
     - Povolení nebo zákaz pro uživatele a server
   * - ``mcprack_user_selection``
     - ``mcprack user server select``
     - Předvybrané servery uživatele
   * - ``mcprack_user_override``
     - ``mcprack user override ...``
     - Vlastní přihlašovací údaje uživatele
   * - ``mcprack_user_config``
     - ``mcprack user config show/download``
     - Jen pro čtení: získání vygenerované konfigurace klienta
   * - ``mcprack_secret``
     - ``mcprack secret ...``
     - Nastavení nebo zrušení tajných klíčů serveru
   * - ``mcprack_template``
     - ``mcprack template ...``
     - Vytvoření, úprava a odebrání šablon
   * - ``mcprack_template_apply``
     - ``mcprack template apply``
     - Použití šablony na uživatele (jednorázové)

.. code-block:: yaml

   - name: Allow Alice to use Zabbix
     vitexsoftware.mcprack.mcprack_user_access:
       username: alice
       server: zabbix
       access: allow
     become: true
