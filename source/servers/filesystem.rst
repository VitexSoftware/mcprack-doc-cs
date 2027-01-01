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

Soubory z chatu (mcprack 1.14 a novější)
----------------------------------------

Doprovodný balíček nastaví ``FS_ROOT={MCPRACK_CHAT_FILES}`` a
``FS_READONLY=false``, pokud správce ``FS_ROOT`` nenastavil sám. Každý uživatel
tak pracuje jen se soubory svých webových chatů, jedna složka na chat. Model čte
přílohy a soubory, které do složky chatu zapíše, se v chatu nabídnou ke stažení; zvukové soubory tam lze i přehrát.

Volání nástroje kteréhokoli serveru s ``{MCPRACK_CHAT_FILES}`` může zapsat i
mimo složky chatů, třeba generátor hudby, který toto makro používá jako
výstupní složku. Takové nové soubory se přidají do aktuálního chatu (mcprack
1.15 a novější), takže je uložený chat uchová.

- Kvóta uživatele takový zápis nezastaví, model na překročení jen upozorní.
- Soubory mimo uložený chat se po ``CHAT_ARTIFACT_TTL_SECONDS`` smažou.
- ``FS_ROOT`` a ``FS_READONLY`` smí nastavit jen správce, uživatel je nepřepíše.

Registrace s kořenovým adresářem
--------------------------------

.. code-block:: bash

   sudo mcprack server edit mcp-server-filesystem --set-env FS_ROOT=/srv/shared
   sudo mcprack server test mcp-server-filesystem
