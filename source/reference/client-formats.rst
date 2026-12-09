Konfigurační formáty klientů
============================

``GET /api/v1/me/config/{client}``, ``/download/{client}`` a ``/view/{client}``
zobrazí konfiguraci klienta. Výchozí nastavení zobrazují jeden agregovaný bod MCP s názvem ``mcprack``
, který exponuje povolené, povolené a vybrané servery pod prostory. Přidejte ``?mode=servers`` (nebo příkazový řádek ``--per-server``)
, aby se zobrazilo jedno přesměrované URL každého vybraného serveru.
Když je povoleno ``OAUTH_ENABLED=true``, mcprack zajistí vestavěnou položku
katalogu ``mcprack-management``. Podléhá běžným ACL a výběru. Výchozí agregát
obsahuje její nástroje pouze po jejím povolení a výběru. Režim ``?mode=servers``
vytvoří samostatný záznam pro každý vybraný server, tedy i pro tuto položku,
pokud je vybrána. Samostatný záznam již není automaticky přidáván do všech
konfigurací. Přímý koncový bod ``/mcp/management`` zůstává dostupný pro klienty,
které ho mají použít výslovně.

.. list-table::
   :header-rows: 1
   :widths: 16 20 24 40

   * - Format
     - File
     - Top-level key
     - Credential
   * - ``claude``
     - ``claude_desktop_config.json``
     - ``mcpServers``
     - Signed token in the URL path
   * - ``claude-code``
     - ``.mcp.json``
     - ``mcpServers``
     - ``Authorization: Bearer ${MCPRACK_TOKEN}`` (none with OAuth)
   * - ``cursor``
     - ``mcp.json``
     - ``mcpServers``
     - Signed token in the URL path
   * - ``hermes``
     - ``~/.hermes/config.yaml``
     - ``mcp_servers``
     - ``Authorization: Bearer ${MCPRACK_TOKEN}`` (value in ``~/.hermes/.env``;
       none with OAuth: ``hermes mcp login <name>``)
   * - ``vscode``, ``copilot``
     - ``mcp.json``
     - ``servers``
     - Signed token in the URL path

Aggregate example (default):

.. code-block:: json

  { "type": "http", "url": "https://mcprack.example.com/proxy/mcp/aggregate/<token>" }

Per-server example (``?mode=servers``):

.. code-block:: json

  {
    "mcpServers": {
      "zabbix": {
        "type": "http",
        "url": "https://mcprack.example.com/proxy/mcp/<token>/<server_id>"
      }
    }
  }

mcprack always renders a server as a network entry with its relay URL, whatever the
backend's real transport is: clients never receive a command to run. (A local
``stdio`` entry with ``command`` and ``args`` appears only as a defensive fallback
for a server that has neither a relay URL nor a ``PUBLIC_BASE_URL`` to build it
from; the sync tools refuse such entries.)

.. warning::

   Files in the path-token formats contain a credential. Do not commit them. For a
   file you can commit, use ``claude-code``.
