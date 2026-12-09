Registrování MCP serveru
========================

Server může být buď **lokální příkaz**, který provede mcprack pro každého uživatele (`stdio`), nebo
**sítový koncový bod**, který mu přenáší (`http` nebo `sse`).

Pomocí příkazového řádku
------------------------

.. code-block:: bash

   # a local stdio server
   sudo mcprack server create zabbix \
       --label "Zabbix" --transport stdio \
       --command /usr/bin/zabbix-mcp \
       --set-env ZABBIX_URL=https://zabbix.example.com/api_jsonrpc.php \
       --enabled
   sudo mcprack secret set zabbix ZABBIX_TOKEN

   # a network server
   sudo mcprack server create netbox \
       --label "NetBox" --transport http \
       --url https://netbox.example.com/mcp --enabled

Příkaz `server vytvořit` je idempotentní: spuštění ho znovu aktualizuje server. Testujte ho:

.. code-block:: bash

   sudo mcprack server test zabbix --timeout 30

Tento příkaz provede rutinu MCP a zobrazí nástroje, zdroje a návody.
Testujte příkaz bez registrování ho (forma používaná balíčky autopkgtests):

.. code-block:: bash

   sudo mcprack server probe /usr/bin/mcp-server-filesystem --set-env FS_READONLY=true

Pomalý server (generování obrázků, dlouhé reporty) může potřebovat víc času,
než je výchozí. Administrátor nastavuje timeout pro server; každý uživatel, který
server smí používat, může na jeho stránce nastavit i **Váš timeout požadavku
(sekundy)**. Osobní hodnota platí jen pro něj, je omezena
``MCP_PROXY_USER_REQUEST_TIMEOUT_MAX`` (900 s) a zruší se volbou *Použít
výchozí timeout*. Reverzní proxy (Apache ``ProxyTimeout``, nginx
``proxy_read_timeout``) musí povolit alespoň stejně dlouhý požadavek.

V grafickém rozhraní
--------------------

*Správa → Servery → Nový* prochází stejnými poli. *Automatické odhalení* navrhne proměnné prostředí ze manifestu nebo dokumentace serveru; navrhované není uloženo do dokončeného formuláře. Vytvoření nebo upravování serveru požaduje znovu zadání hesla, pokud jste se nedávno přihlásili
(:doc:`../security/reauthentication`).

.. figure:: /_static/screenshots/admin-servers.png
   :alt: Správa → Všechny servery
   :width: 100%

   Správa → Všechny servery

.. figure:: /_static/screenshots/admin-server-new.png
   :alt: Správa → Formulář nového serveru
   :width: 100%

   Správa → Formulář nového serveru

Pravidla pro příkazy a URL
Ověřují se při uložení serveru **a** opět při jeho použití (:doc:`../security/policies`):
Příkaz v `/tmp`, `/var/tmp`, `/dev/shm`... nebo relativní cesta je odmítnut. `ALLOWED_COMMAND_DIRS` vytvoří dovolenou listu.

URL musí být `http` nebo `https`, bez údajů o autorizaci, a musí neukazovat na adresu link-local nebo metadata cloudu.
----------------------------------------------------------------------------------------------------------------------

`příkaz` předchozí `url`, pokud jsou nastaveny; nevyplňujte nevyužívaný jeden.
Instalace balíčků pro server

- A command in ``/tmp``, ``/var/tmp``, ``/dev/shm`` ... or a relative path is
  refused. ``ALLOWED_COMMAND_DIRS`` makes this an allowlist.
- A URL must be ``http`` or ``https``, without credentials, and must not point at
  a link-local or cloud metadata address.
- ``command`` wins over ``url`` when both are set; leave the unused one empty.

Zapnutí a vypnutí
-----------------

*Admin → Install* installs a pip or npm package or pulls a Docker image and
registers it. Inputs are validated, packages must be pinned to an exact version
(``INSTALL_REQUIRE_PINNED``), pip installs wheels only
(``INSTALL_ALLOW_SOURCE_BUILDS`` changes that) and npm never runs lifecycle
scripts. If you use ``ALLOWED_COMMAND_DIRS`` include
``/var/lib/mcprack/installs``.

.. figure:: /_static/screenshots/admin-install.png
   :alt: Správa → Instalace nového serveru
   :width: 100%

   Správa → Instalace nového serveru


Servers that register themselves
--------------------------------

A server shipped as a Debian package with a *companion* package appears in the
catalog as soon as the companion is installed — see :doc:`../servers/index`.

Enabling and disabling
----------------------

.. code-block:: bash

   sudo mcprack server disable zabbix     # hides it from everybody
   sudo mcprack server enable zabbix
   sudo mcprack server show zabbix
   sudo mcprack server list
