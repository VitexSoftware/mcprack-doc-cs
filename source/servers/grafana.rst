mcp-server-grafana
==================

.. image:: /_static/logos/grafana.png
   :alt: grafana logo
   :width: 96px
   :align: right

MCP server pro **Grafanu**: dashboardy, datové zdroje, dotazy do Prometheus
a Loki, pravidla upozornění, incidenty a anotace. Doprovodný balíček:
``mcprack-mcp-server-grafana``. Program: ``/usr/bin/mcp-server-grafana``.

Zabalený fork projektu `grafana/mcp-grafana
<https://github.com/grafana/mcp-grafana>`_ (Apache-2.0).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-grafana

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``GRAFANA_URL``
     - ano
     - URL instance Grafany (výchozí ``http://localhost:3000``)
   * - ``GRAFANA_SERVICE_ACCOUNT_TOKEN``
     - doporučená
     - Token servisního účtu (úložiště tajemství)
   * - ``GRAFANA_USERNAME`` / ``GRAFANA_PASSWORD``
     - ne
     - Základní ověření jako náhrada tokenu
   * - ``GRAFANA_ORG_ID``
     - ne
     - ID organizace u instancí s více organizacemi
   * - ``GRAFANA_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) spouští s ``--disable-write``
   * - ``GRAFANA_USAGE_STATS``
     - ne
     - Spouštěč v Debianu má výchozí ``disabled``

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-grafana
   sudo mcprack server edit mcp-server-grafana \
       --set-env GRAFANA_URL=https://grafana.example.com \
       --add-secret-key GRAFANA_SERVICE_ACCOUNT_TOKEN
   sudo mcprack secret set mcp-server-grafana GRAFANA_SERVICE_ACCOUNT_TOKEN

Režim jen pro čtení: zápisové nástroje zůstávají vypnuté, dokud nenastavíte
``GRAFANA_READ_ONLY=false``.

Nástroje
--------

Dashboardy, dotazy panelů, upozorňování, incidenty a anotace. Přesný počet závisí
na tom, které skupiny nástrojů z původního projektu zapnete; zabalený spouštěč má
zápisy ve výchozím stavu vypnuté.
