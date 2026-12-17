mcp-server-relate
=================

MCP server pro vestavěnou grafovou databázi **Relate** (property graph)
s jazykem Cypher. Doprovodný balíček: ``mcprack-mcp-server-relate``. Program:
``/usr/bin/mcp-server-relate``.

Fork projektu `relatedb/relate <https://github.com/relatedb/relate>`_.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-relate

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``MCP_SERVER_RELATE_DATABASE``
     - ne
     - Adresář databáze (výchozí ``$XDG_DATA_HOME/relate/mcp``)
   * - ``MCP_SERVER_RELATE_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) otevírá úložiště jen pro čtení

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-relate
   sudo mcprack server edit mcp-server-relate \
       --set-env MCP_SERVER_RELATE_DATABASE=/var/lib/relate/mcp

Režim jen pro čtení: doprovodný balíček nastavuje
``MCP_SERVER_RELATE_READ_ONLY=true``.

Nástroje
--------

Dotazy v Cypheru a nástroje pro správu grafu nad nastaveným adresářem databáze
Relate. Zápisy vyžadují ``MCP_SERVER_RELATE_READ_ONLY=false``.
