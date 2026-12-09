MCP server pro výměnní kurzy, konverze a historii České národní banky
=====================================================================

z instance `cnb-cache <https://github.com/Spoje-NET/CNB-Cache>`_ . Souběžný balíček: ``mcprack-mcp-server-cnb-cache``. Binární: ``/usr/bin/mcp-server-cnb-cache``.
Všechny nástroje jsou pouze pro čtení.
Konfigurace

- Proměnná

.. code-block:: bash

   sudo apt install mcprack-mcp-server-cnb-cache

Nutná
-----

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``CNB_CACHE_URL``
     - yes
     - Base URL of the cnb-cache web interface
   * - ``CNB_CACHE_TIMEOUT``
     - no
     - Request timeout in seconds
   * - ``CNB_CACHE_READ_ONLY``
     - no
     - Accepted for uniformity; all tools are already read-only

Vyhledávání kurzu výměnného převodu a historických řad pro konfigurovaný instance cnb-cache.

.. code-block:: bash

   sudo mcprack server show mcp-server-cnb-cache
   sudo mcprack server edit mcp-server-cnb-cache \
       --set-env CNB_CACHE_URL=https://cnb-cache.example.com

Tools
-----

Exchange-rate lookup, currency conversion and historical series against the
configured cnb-cache instance.
