Formáty konfigurace klientů
===========================

``GET /api/v1/me/config/{client}``, ``/download/{client}`` a ``/view/{client}``
vytvářejí konfiguraci klienta. Ve výchozím stavu obsahuje jeden agregovaný MCP
endpoint s názvem ``mcprack``, který pod jmennými prostory zpřístupňuje zapnuté,
povolené a vybrané servery uživatele. Chcete-li místo toho jednu URL relé na
každý vybraný server, přidejte ``?mode=servers`` (nebo v CLI ``--per-server``).

Při zapnutém OAuth mcprack zaregistruje do katalogu server
``mcprack-management``. Pokud ho administrátor povolí a uživatel vybere, agregát
připojí jeho nástroje pod tímto jmenným prostorem. Jako samostatná URL se do
každé generované konfigurace nepřidává; klientovi stále stačí jediná položka
s běžnou agregovanou URL.

.. list-table::
   :header-rows: 1
   :widths: 16 20 24 40

   * - Formát
     - Soubor
     - Klíč nejvyšší úrovně
     - Přihlašovací údaj
   * - ``claude``
     - ``claude_desktop_config.json``
     - ``mcpServers``
     - Podepsaný token v cestě URL
   * - ``claude-code``
     - ``.mcp.json``
     - ``mcpServers``
     - ``Authorization: Bearer ${MCPRACK_TOKEN}`` (s OAuth žádný)
   * - ``cursor``
     - ``mcp.json``
     - ``mcpServers``
     - Podepsaný token v cestě URL
   * - ``codex``
     - ``~/.codex/config.toml``
     - ``mcp_servers`` (TOML)
     - ``bearer_token_env_var = "MCPRACK_TOKEN"`` (hodnota v ``~/.codex/.env``;
       s OAuth žádný: ``codex mcp login <name>``)
   * - ``hermes``
     - ``~/.hermes/config.yaml``
     - ``mcp_servers``
     - ``Authorization: Bearer ${MCPRACK_TOKEN}`` (hodnota v ``~/.hermes/.env``;
       s OAuth žádný: ``hermes mcp login <name>``)
   * - ``vscode``, ``copilot``
     - ``mcp.json``
     - ``servers``
     - Podepsaný token v cestě URL

Příklad agregátu (výchozí):

.. code-block:: json

  { "type": "http", "url": "https://mcprack.example.com/proxy/mcp/aggregate/<token>" }

Příklad po serverech (``?mode=servers``):

.. code-block:: json

  {
    "mcpServers": {
      "zabbix": {
        "type": "http",
        "url": "https://mcprack.example.com/proxy/mcp/<token>/<server_id>"
      }
    }
  }

mcprack vždy vykreslí server jako síťovou položku s URL jeho relé, ať je skutečný
transport backendu jakýkoli: klient nikdy nedostane příkaz ke spuštění. (Lokální
položka ``stdio`` s ``command`` a ``args`` se objeví jen jako obranná záloha pro
server, který nemá URL relé ani ``PUBLIC_BASE_URL``, z níž by ji šlo sestavit;
synchronizační nástroje takové položky odmítají.)

.. warning::

   Soubory ve formátech s tokenem v cestě obsahují přihlašovací údaj.
   Neukládejte je do repozitáře. Pro soubor, který uložit lze, použijte
   ``claude-code``.
