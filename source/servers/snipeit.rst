mcp-server-snipeit
==================

.. image:: /_static/logos/snipeit.png
   :alt: snipeit logo
   :width: 96px
   :align: right

MCP server pro evidenci majetku **Snipe-IT**: majetek, license, uživatelé,
spotřební materiál, příslušenství a související inventář. Doprovodný balíček:
``mcprack-mcp-server-snipeit``. Program: ``/usr/bin/mcp-server-snipeit``.

Fork projektu `jameshgordy/snipeit-mcp
<https://github.com/jameshgordy/snipeit-mcp>`_ (MIT), upravený pro Debian a
mcprack.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-snipeit

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``SNIPEIT_URL``
     - ano
     - Základní URL instance Snipe-IT (``https://...``)
   * - ``SNIPEIT_TOKEN``
     - ano (stdio)
     - Osobní API token (úložiště tajemství)
   * - ``SNIPEIT_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) odmítá nástroje, které mění
       stav
   * - ``SNIPEIT_ALLOWED_TOOLS``
     - ne
     - Volitelný seznam povolených nástrojů oddělených čárkou

Při použití přes mcprack ponechte ``MCP_TRANSPORT`` na ``stdio``. Volitelné
proměnné posuzovacího backendu (``JUDGMENT_*``) zapínají nástroje pro hledání
duplicit; bez nastavení se nepoužívají.

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-snipeit
   sudo mcprack server edit mcp-server-snipeit \
       --set-env SNIPEIT_URL=https://snipeit.example.com \
       --add-secret-key SNIPEIT_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-snipeit SNIPEIT_TOKEN

Režim jen pro čtení: měnící nástroje zůstávají vypnuté, dokud nenastavíte
``SNIPEIT_READ_ONLY=false``.

Nástroje
--------

Asi 40 nástrojů pro majetek, license, uživatele a související záznamy a navíc dva
volitelné nástroje pro kvalitu dat, je-li nastaven posuzovací backend.
