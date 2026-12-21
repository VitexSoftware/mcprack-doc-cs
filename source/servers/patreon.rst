mcp-server-patreon
==================

.. image:: /_static/logos/patreon.png
   :alt: patreon logo
   :width: 96px
   :align: right

MCP server pro data vašeho účtu tvůrce na **Patreonu** přes stdio. Doprovodný
balíček: ``mcprack-mcp-server-patreon``. Program:
``/usr/bin/mcp-server-patreon``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-patreon

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``PATREON_ACCESS_TOKEN``
     - ano
     - Přístupový token tvůrce (úložiště tajemství)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-patreon
   sudo mcprack server edit mcp-server-patreon --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-patreon <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: všechny nástroje data jen čtou; přepínač zápisu neexistuje.

Nástroje
--------

- ``fetch_identity``, ``fetch_campaigns``, ``fetch_campaign``, ``fetch_members``,
  ``fetch_posts``, ``fetch_post`` a další čtecí nástroje.
