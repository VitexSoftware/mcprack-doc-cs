mcp-server-cnb-cache
====================

.. image:: /_static/logos/cnb-cache.png
   :alt: cnb-cache logo
   :width: 96px
   :align: right

MCP server pro kurzy **České národní banky**, převody měn a historii z instance
`cnb-cache <https://github.com/Spoje-NET/CNB-Cache>`_. Doprovodný balíček:
``mcprack-mcp-server-cnb-cache``. Program: ``/usr/bin/mcp-server-cnb-cache``.

Všechny nástroje jsou jen pro čtení.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-cnb-cache

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``CNB_CACHE_URL``
     - ano
     - Základní URL webového rozhraní cnb-cache
   * - ``CNB_CACHE_TIMEOUT``
     - ne
     - Časový limit požadavku v sekundách
   * - ``CNB_CACHE_READ_ONLY``
     - ne
     - Přijímá se kvůli jednotnosti; všechny nástroje už jen čtou

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-cnb-cache
   sudo mcprack server edit mcp-server-cnb-cache \
       --set-env CNB_CACHE_URL=https://cnb-cache.example.com

Nástroje
--------

Vyhledání kurzu, převod měn a historické řady z nastavené instance cnb-cache.
