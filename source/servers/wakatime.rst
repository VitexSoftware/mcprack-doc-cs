mcp-server-wakatime
===================

.. image:: /_static/logos/wakatime.png
   :alt: wakatime logo
   :width: 96px
   :align: right

MCP server, který přes stdio zpřístupňuje souhrny z **WakaTime**. Doprovodný
balíček: ``mcprack-mcp-server-wakatime``. Program:
``/usr/bin/mcp-server-wakatime``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-wakatime

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``WAKATIME_API_KEY``
     - ano
     - API klíč WakaTime (úložiště tajemství)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-wakatime
   sudo mcprack server edit mcp-server-wakatime --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-wakatime <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: oba nástroje jen čtou, takže přepínač neexistuje.

Nástroje
--------

- Dva souhrnné nástroje jen pro čtení, které zprostředkují WakaTime Summaries API
  a vracejí surový JSON.
