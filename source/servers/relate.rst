mcp-server-relate
=================

Sever pro vloženou databázi **Relate** Cypher vlastností grafové databáze. Společný balíček: ``mcprack-mcp-server-relate``. Binární: ``/usr/bin/mcp-server-relate``.
Fork z `relatedb/relate <https://github.com/relatedb/relate>`_.

Konfigurace

.. code-block:: bash

   sudo apt install mcprack-mcp-server-relate

Configuration
-------------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``MCP_SERVER_RELATE_DATABASE``
     - no
     - Database directory (default ``$XDG_DATA_HOME/relate/mcp``)
   * - ``MCP_SERVER_RELATE_READ_ONLY``
     - no
     - ``true`` (companion default) opens the store read-only

Chování čtení pouze: společník nastavuje ``MCP_SERVER_RELATE_READ_ONLY=true``.

.. code-block:: bash

   sudo mcprack server show mcp-server-relate
   sudo mcprack server edit mcp-server-relate \
       --set-env MCP_SERVER_RELATE_DATABASE=/var/lib/relate/mcp

Nástroje

Nástroje pro připojení k provedení dotazů Cypher a správy grafu pro konfigurovanou adresář databáze Relate. Zápis vyžaduje ``MCP_SERVER_RELATE_READ_ONLY=false``.
-----------------------------------------------------------------------------------------------------------------------------------------------------------------

Cypher query and graph-management tools against the configured Relate database
directory. Writes require ``MCP_SERVER_RELATE_READ_ONLY=false``.
