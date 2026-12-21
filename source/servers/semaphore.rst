mcp-server-semaphore
====================

.. image:: /_static/logos/semaphore.png
   :alt: semaphore logo
   :width: 96px
   :align: right

MCP server pro **Semaphore UI**, webové rozhraní k Ansible. Doprovodný balíček:
``mcprack-mcp-server-semaphore``. Program: ``/usr/bin/mcp-server-semaphore``
(``semaphore-mcp`` je alias). Adresář se zdroji původního projektu je
``semaphore-mcp-server``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-semaphore

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 25 15 60

   * - Proměnná
     - Výchozí
     - Význam
   * - ``SEMAPHORE_URL``
     -
     - Základní URL instance Semaphore UI
   * - ``SEMAPHORE_TOKEN``
     -
     - API Bearer token (vytvoříte ho v Semaphore UI)
   * - ``READ_ONLY``
     - ``true``
     - ``false`` zapne zápisové operace (vytváření, spouštění, zastavování,
       mazání)
   * - ``DEBUG``
     - nenastaveno
     - ``true`` zapne podrobné logování

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-semaphore \
       --set-env SEMAPHORE_URL=https://semaphore.example.com \
       --add-secret-key SEMAPHORE_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-semaphore SEMAPHORE_TOKEN

Spuštění úlohy spouští playbook Ansible, takže může změnit skutečné systémy.
Většině uživatelů ponechte server jen pro čtení a Semaphore dejte token, jehož
práva k projektům odpovídají tomu, co daný člověk smí dělat.

Nástroje
--------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Skupina
     - Příklady
   * - Projekty
     - ``project_list/get/create/delete``
   * - Úlohy
     - ``task_list/get/launch/stop/delete``, ``task_output``
   * - Šablony
     - ``template_list/get/create/delete``
   * - Inventáře, repozitáře, prostředí, klíče
     - ``inventory_*``, ``repository_*``, ``environment_*``, ``key_*``
   * - Plány a události
     - ``schedule_create/delete/list``, ``event_list``
   * - Server a uživatel
     - ``server_info``, ``server_ping``, ``user_get_current``, ``user_tokens``
