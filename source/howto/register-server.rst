Registrace MCP serveru
======================

Server je buď **lokální příkaz**, který mcprack spouští pro každého uživatele
(``stdio``), nebo **síťový endpoint**, na který požadavky předává (``http`` nebo
``sse``).

Z příkazového řádku
-------------------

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

``server create`` je idempotentní: opětovné spuštění server aktualizuje.
Vyzkoušejte ho:

.. code-block:: bash

   sudo mcprack server test zabbix --timeout 30

Příkaz provede MCP handshake a vypíše nástroje, zdroje a prompty. Příkaz lze
otestovat i bez registrace (tvar používaný v autopkgtestech balíčků):

.. code-block:: bash

   sudo mcprack server probe /usr/bin/mcp-server-filesystem --set-env FS_READONLY=true

Pomalý server (generování obrázků, dlouhé sestavy) může potřebovat více času, než
je výchozí. Administrátor nastavuje časový limit pro každý server; každý
uživatel, který smí server používat, si na jeho stránce může nastavit také
**Your request timeout (seconds)**. Osobní hodnota platí jen pro daného
uživatele, je omezena volbou ``MCP_PROXY_USER_REQUEST_TIMEOUT_MAX`` (900 s) a
odstraní se přes *Use default timeout*. Reverzní proxy (Apache ``ProxyTimeout``,
nginx ``proxy_read_timeout``) musí dovolit alespoň stejně dlouhou dobu.

Ve webovém rozhraní
-------------------

*Admin → Servers → New* vás provede stejnými poli. *Autodetect* navrhne proměnné
prostředí z manifestu nebo dokumentace serveru; návrhy se neuloží, dokud
formulář neodešlete. Při vytvoření nebo úpravě serveru budete vyzváni k
opětovnému potvrzení hesla, pokud jste se nepřihlásili nedávno
(:doc:`../security/reauthentication`).

.. figure:: /_static/screenshots/admin-servers.png
   :alt: Admin → All Servers
   :width: 100%

   Admin → All Servers

.. figure:: /_static/screenshots/admin-server-new.png
   :alt: Admin → formulář nového serveru
   :width: 100%

   Admin → formulář nového serveru

Pravidla pro příkazy a URL
--------------------------

Obojí se kontroluje při uložení serveru **a** znovu při jeho použití
(:doc:`../security/policies`):

- Příkaz v ``/tmp``, ``/var/tmp``, ``/dev/shm`` ... nebo relativní cesta se
  odmítne. ``ALLOWED_COMMAND_DIRS`` z toho udělá seznam povolených adresářů.
- URL musí být ``http`` nebo ``https``, bez přihlašovacích údajů, a nesmí mířit
  na link-local adresu ani na adresu cloudových metadat.
- Jsou-li nastaveny ``command`` i ``url``, má přednost ``command``; nepoužívané
  pole ponechte prázdné.

Instalace balíčků pro server
----------------------------

*Admin → Install* nainstaluje balíček pip nebo npm, případně stáhne obraz Dockeru,
a zaregistruje ho. Vstupy se validují, balíčky musí být připnuté na přesnou verzi
(``INSTALL_REQUIRE_PINNED``), pip instaluje jen wheely (mění to
``INSTALL_ALLOW_SOURCE_BUILDS``) a npm nikdy nespouští skripty životního cyklu.
Používáte-li ``ALLOWED_COMMAND_DIRS``, zahrňte do něj
``/var/lib/mcprack/installs``.

.. figure:: /_static/screenshots/admin-install.png
   :alt: Admin → Install New Server
   :width: 100%

   Admin → Install New Server


Servery, které se registrují samy
---------------------------------

Server dodávaný jako debianí balíček s *doprovodným* balíčkem se objeví v
katalogu, jakmile doprovodný balíček nainstalujete — viz :doc:`../servers/index`.

Zapnutí a vypnutí
-----------------

.. code-block:: bash

   sudo mcprack server disable zabbix     # hides it from everybody
   sudo mcprack server enable zabbix
   sudo mcprack server show zabbix
   sudo mcprack server list
