mcp-server-magento
==================

.. image:: /_static/logos/magento.png
   :alt: magento logo
   :width: 96px
   :align: right

MCP server pro **Magento 2** přes jeho REST API: produkty, sklad, kategorie,
objednávky a tržby. Napsaný v Node.js. Doprovodný balíček:
``mcprack-mcp-server-magento``. Program: ``/usr/bin/mcp-server-magento``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-magento

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``MAGENTO_API_TOKEN``
     - ano
     - Bearer token (úložiště tajemství)
   * - ``MAGENTO_BASE_URL``
     - ano
     - Základní URL REST API, např. ``https://shop.example.com/rest/V1``
   * - ``MAGENTO_READ_ONLY``
     - ne
     - Doprovodný balíček nastavuje ``true``; skryje
       ``update_product_attribute``
   * - ``MAGENTO_INSECURE_TLS``
     - ne
     - ``true`` vypne ověřování TLS (jen pro vývoj)
   * - ``MAGENTO_TIMEOUT_MS``
     - ne
     - Časový limit HTTP v milisekundách (výchozí ``30000``)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-magento
   sudo mcprack server edit mcp-server-magento --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-magento <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: doprovodný balíček nastavuje ``MAGENTO_READ_ONLY=true``.

Nástroje
--------

- Jen čtení: ``get_product_by_sku``, ``get_product_by_id``, ``search_products``,
  ``advanced_product_search``, ``get_product_categories``,
  ``get_related_products``, ``get_product_stock``, ``get_product_attributes``,
  ``get_revenue``, ``get_order_count``, ``get_product_sales``,
  ``get_revenue_by_country``, ``get_customer_ordered_products_by_email``.
- Měnící (vyžadují ``MAGENTO_READ_ONLY=false``): ``update_product_attribute``.
