MCP server pro WakaTime
=======================

Jedná se o MCP server, který poskytuje přehledy z **WakaTime** přes stdio. Součástí je spolu s ním kompanieonční balíček: ``mcprack-mcp-server-wakatime``. Binář: ``/usr/bin/mcp-server-wakatime``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-wakatime

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``WAKATIME_API_KEY``
     - yes
     - WakaTime API key (secret store)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-wakatime
   sudo mcprack server edit mcp-server-wakatime --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-wakatime <SECRET_VARIABLE>

Zaměňte ``<SECRET_VARIABLE>`` každým klíčovým slovesem z tabulky.

Pouze čtení: Oba nástroje jsou čtené pouze, takže žádný přepínač čtení neexistuje.

Nástroje
--------

- Dva čtené nástroje pro zpracování API WakaTime Summaries a návrat raw JSON.
