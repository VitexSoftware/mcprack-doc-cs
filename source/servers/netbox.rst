MCP server pro **NetBox** infrastrukturní data (zdrojový repozitář: `netboxlabs/netbox-mcp-server <https://github.com/netbox-community/netbox-mcp-server>`__). Doprovodný balíček: ``netboxlabs/netbox-mcp-server``. Binární soubor: ``mcprack-mcp-server-netbox``.
===================================================================================================================================================================================================================================================================

Konfigurace

.. code-block:: bash

   sudo apt install mcprack-mcp-server-netbox

Configuration
-------------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``NETBOX_URL``
     - yes
     - NetBox base URL
   * - ``NETBOX_TOKEN``
     - yes
     - API token (secret store)
   * - ``VERIFY_SSL``
     - no
     - Verify certificates (default ``true``)
   * - ``NETBOX_TIMEOUT``
     - no
     - Request timeout in seconds (default ``30.0``)
   * - ``NETBOX_READONLY``
     - no
     - ``true`` by default; guards the REST client against writes
   * - ``TRANSPORT``
     - no
     - ``stdio`` (default) or ``http``; mcprack needs ``stdio``
   * - ``ENABLE_PLUGIN_DISCOVERY``
     - no
     - Discover plugin object types at startup (default ``false``)

Změňte `<SEKRETNÍ_PROMĚNNÁ>` na každou sekretní proměnnou z tabulky.

.. code-block:: bash

   sudo mcprack server show mcp-server-netbox
   sudo mcprack server edit mcp-server-netbox --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-netbox <SECRET_VARIABLE>

Pouze čtení: Všechna nástrojí jsou pouze pro čtení.

Nástroje

``false``, ``<SECRET_VARIABLE>``, ``netbox_get_objects``, ``netbox_get_object_by_id``.
--------------------------------------------------------------------------------------

- ``netbox_get_objects``, ``netbox_get_object_by_id``, ``netbox_search_objects``, ``netbox_get_changelogs``.
