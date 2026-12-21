mcp-server-netbox
=================

.. image:: /_static/logos/netbox.png
   :alt: netbox logo
   :width: 96px
   :align: right

MCP server **jen pro čtení** pro data o infrastruktuře z **NetBoxu** (původní
projekt: ``netboxlabs/netbox-mcp-server``). Doprovodný balíček:
``mcprack-mcp-server-netbox``. Program: ``/usr/bin/mcp-server-netbox``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-netbox

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``NETBOX_URL``
     - ano
     - Základní URL NetBoxu
   * - ``NETBOX_TOKEN``
     - ano
     - API token (úložiště tajemství)
   * - ``VERIFY_SSL``
     - ne
     - Ověřovat certifikáty (výchozí ``true``)
   * - ``NETBOX_TIMEOUT``
     - ne
     - Časový limit požadavku v sekundách (výchozí ``30.0``)
   * - ``NETBOX_READONLY``
     - ne
     - Ve výchozím stavu ``true``; chrání REST klienta před zápisy
   * - ``TRANSPORT``
     - ne
     - ``stdio`` (výchozí) nebo ``http``; mcprack potřebuje ``stdio``
   * - ``ENABLE_PLUGIN_DISCOVERY``
     - ne
     - Zjišťovat při startu typy objektů z pluginů (výchozí ``false``)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-netbox
   sudo mcprack server edit mcp-server-netbox --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-netbox <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: všechny nástroje jen čtou.

Nástroje
--------

- ``netbox_get_objects``, ``netbox_get_object_by_id``, ``netbox_search_objects``,
  ``netbox_get_changelogs``.
