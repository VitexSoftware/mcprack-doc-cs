MCP Server pro **Semaphore UI**, webové rozhraní pro Ansible. Společný balíček: `mcprack-mcp-server-semaphore`. Binární soubor: `/usr/bin/mcp-server-semaphore` (`semaphore-mcp` je alias). Adresář zdrojového kódu se nachází v `semaphore-mcp-server`.
========================================================================================================================================================================================================================================================

An MCP server for **Semaphore UI**, the web interface for Ansible. Companion
package: ``mcprack-mcp-server-semaphore``. Binary:
Konfigurace
Údaje

.. code-block:: bash

   sudo apt install mcprack-mcp-server-semaphore

Výchozí
-------

.. list-table::
   :header-rows: 1
   :widths: 25 15 60

   * - Variable
     - Default
     - Meaning
   * - ``SEMAPHORE_URL``
     - 
     - Base URL of the Semaphore UI instance
   * - ``SEMAPHORE_TOKEN``
     - 
     - API Bearer token (create it in the Semaphore UI)
   * - ``READ_ONLY``
     - ``true``
     - ``false`` enables write operations (creating, launching, stopping, deleting)
   * - ``DEBUG``
     - unset
     - ``true`` for verbose logging

Registration:

.. code-block:: bash

   sudo mcprack server edit mcp-server-semaphore \
       --set-env SEMAPHORE_URL=https://semaphore.example.com \
       --add-secret-key SEMAPHORE_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-semaphore SEMAPHORE_TOKEN

sudo mcprack server edit mcp-server-semaphore \
       --set-env SEMAPHORE_URL=https://semaphore.example.com \
       --add-secret-key SEMAPHORE_TOKEN --allow-user-override

sudo mcprack secret set mcp-server-semaphore SEMAPHORE_TOKEN
------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Group
     - Examples
   * - Projects
     - ``project_list/get/create/delete``
   * - Tasks
     - ``task_list/get/launch/stop/delete``, ``task_output``
   * - Templates
     - ``template_list/get/create/delete``
   * - Inventories, repositories, environments, keys
     - ``inventory_*``, ``repository_*``, ``environment_*``, ``key_*``
   * - Schedules and events
     - ``schedule_create/delete/list``, ``event_list``
   * - Server and user
     - ``server_info``, ``server_ping``, ``user_get_current``, ``user_tokens``
