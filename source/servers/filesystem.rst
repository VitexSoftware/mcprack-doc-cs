mcp-server-filesystem
=====================

.. image:: /_static/logos/filesystem.png
   :alt: filesystem logo
   :width: 96px
   :align: right

MCP server zpřístupňující operace se **souborovým systémem** Linuxu, postavený na
FastMCP. Doprovodný balíček: ``mcprack-mcp-server-filesystem``. Program:
``/usr/bin/mcp-server-filesystem``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-filesystem

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Proměnná
     - Význam
   * - ``FS_ROOT``
     - Adresář, ve kterém musí ležet každá cesta (výchozí: pracovní adresář při
       startu). Cesty se vyhodnocují vůči němu a odmítnou se, pokud z něj
       unikají.
   * - ``FS_READONLY``
     - Ve výchozím stavu ``true``; ``false`` povolí měnící nástroje. Prázdná nebo
       nenastavená hodnota znamená jen čtení.

Nástroje
--------

- Jen čtení: ``list_dir``, ``read_file``, ``stat``, ``exists``, ``glob_search``.
- Měnící (vyžadují ``FS_READONLY=false``): ``write_file``, ``mkdir``, ``delete``,
  ``move``, ``copy``.

.. warning::

   Pod mcprackem běží server jako uživatel služby ``mcprack`` **na stroji
   s mcprackem**, takže ``FS_ROOT`` je adresář tohoto stroje a soubory musí být
   pro tohoto uživatele čitelné. Nasměrujte ``FS_ROOT`` na vyhrazený adresář,
   nikdy na ``/``, a ponechte ``FS_READONLY=true``, pokud uživatelé opravdu
   nepotřebují zapisovat.

Registrace s kořenovým adresářem
--------------------------------

.. code-block:: bash

   sudo mcprack server edit mcp-server-filesystem --set-env FS_ROOT=/srv/shared
   sudo mcprack server test mcp-server-filesystem
