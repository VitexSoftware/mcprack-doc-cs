mcp-server-zabbix
=================

.. image:: /_static/logos/zabbix.png
   :alt: zabbix logo
   :width: 96px
   :align: right

MCP server, který dává **úplný přístup k Zabbix API přes tři nástroje** (Zabbix
6.0+; původní projekt: ``mpeirone/zabbix-mcp-server``). Doprovodný balíček:
``mcprack-mcp-server-zabbix``. Program: ``/usr/bin/mcp-server-zabbix``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-zabbix

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``ZABBIX_URL``
     - ano
     - URL serveru Zabbix
   * - ``ZABBIX_TOKEN``
     - ano
     - API token (úložiště tajemství); případně ``ZABBIX_USER`` +
       ``ZABBIX_PASSWORD``
   * - ``READ_ONLY``
     - ne
     - Ve výchozím stavu ``true``; ``false`` povolí zápisové metody API
   * - ``VERIFY_SSL``
     - ne
     - Ověřovat certifikáty (výchozí ``true``)
   * - ``ZABBIX_API_WHITELIST, ZABBIX_API_BLACKLIST``
     - ne
     - Seznamy regulárních výrazů povolených a zakázaných metod API
   * - ``ZABBIX_API_TIMEOUT``
     - ne
     - Sekundy (výchozí ``30``)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-zabbix
   sudo mcprack server edit mcp-server-zabbix --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-zabbix <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: ve výchozím stavu zapnutý (``READ_ONLY=true``).

Nástroje
--------

- ``zabbix_api`` (volá libovolnou metodu API), ``zabbix_api_list``,
  ``zabbix_api_docs``.
