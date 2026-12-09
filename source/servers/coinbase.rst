mcp-server-coinbase
===================

Server MCP pro **Coinbase Advanced Trade API**: prostřednictvím něj lze získat účetové zůstatky, tržní data a objednávky. Balíček: ``coinbase-mcp-server``, doprovodný balíček: ``mcprack-mcp-server-coinbase``. Doprovodný balíček: ``mcprack-mcp-server-coinbase``. Binary: ``/usr/bin/coinbase-mcp-server``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-coinbase

Configuration
-------------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``COINBASE_API_KEY_NAME``
     - yes
     - Coinbase API key name (secret store)
   * - ``COINBASE_PRIVATE_KEY``
     - yes
     - Matching private key (secret store)

Nástroje

.. code-block:: bash

   sudo mcprack server show mcp-server-coinbase
   sudo mcprack server edit mcp-server-coinbase --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-coinbase <SECRET_VARIABLE>

dotazování na účet a zůstatek, tržní data a umístění objednávek; pro současnou seznam nástrojů přečtěte upstream README.

   Tento server může provádět **skutečné obchodování** s platnými klíči. Vytvořte API klíče s nejširším oprávněním, testujte s klíčem, který není schopen obchodovat, a nikdy nepuštějte asistenta ke stahování neohlášeného obchodování.

Tools
-----

- Account and balance queries, market data and order placement; see the upstream README for the current tool list.

.. warning::

   This server can place **real trades** with valid keys. Create API keys with the narrowest permissions, test with a key that cannot trade, and never let an assistant trade unattended.
