Udělení přístupu
================

Vytvoření uživatele
-------------------

.. code-block:: bash

   sudo mcprack user create --username alice --email alice@example.com
   sudo mcprack user promote alice        # make an administrator

Uživatelé z LDAP vznikají při prvním přihlášení
(:doc:`../security/authentication`); při ``STRICT_SERVER_PERMISSIONS`` nevidí
nic, dokud jim neudělíte přístup.

.. figure:: /_static/screenshots/admin-users.png
   :alt: Admin → All Users
   :width: 100%

   Admin → All Users

Povolení serverů
----------------

.. code-block:: bash

   sudo mcprack user server allow alice zabbix
   sudo mcprack user server deny alice zabbix
   sudo mcprack user server list alice

Uživatelé mohou o přístup také požádat z karty zakázaného serveru. Čekající
žádosti vyřídíte v *Admin → Access Requests*. Schválením žádosti uživatel smí
server používat, ale k odběru se automaticky nepřihlásí; musí si ho na stránce
*MCP servers* přepnout na *Subscribe*. Zamítnutou žádost lze později podat znovu.

Předvyberte uživateli servery (to, co skončí v jeho vygenerované konfiguraci):

.. code-block:: bash

   sudo mcprack user server select alice zabbix netbox

Použití šablony
---------------

.. code-block:: bash

   sudo mcprack template create support --label "Support team"
   sudo mcprack template set-servers support --allow zabbix --allow netbox --select zabbix
   sudo mcprack template apply support alice

Osobní přihlašovací údaje
-------------------------

Pokud server dovoluje přepsání hodnot, může uživatel — nebo administrátor za něj
— nastavit osobní hodnoty:

.. code-block:: bash

   sudo mcprack user override set alice zabbix ZABBIX_TOKEN=...
   sudo mcprack user override list alice zabbix
   sudo mcprack user override reset alice zabbix

.. note::

   Pro tajemství dejte přednost webovému rozhraní (*Overrides*) nebo REST API:
   hodnota zadaná na příkazovém řádku je vidět v seznamu procesů. Co smí
   přepsaná hodnota obsahovat, popisuje :doc:`../concepts/access-control`.

Odebrání přístupu
-----------------

.. code-block:: bash

   sudo mcprack user disable alice          # blocks sign-in, ends sessions, stops processes
   sudo mcprack user revoke-tokens alice    # kills proxy URLs, API tokens, OAuth tokens
   sudo mcprack user delete alice

Zablokováním nebo smazáním uživatele se zastaví jeho běžící procesy MCP serverů.
Po ``revoke-tokens`` uživateli účet zůstane a stáhne si novou konfiguraci.
Administrátoři mají tytéž akce v *Admin → Users* („Revoke all tokens“) a v
``POST /api/v1/admin/users/{id}/revoke-tokens``.
