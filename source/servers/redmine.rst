mcp-server-redmine
==================

.. image:: /_static/logos/redmine.png
   :alt: redmine logo
   :width: 96px
   :align: right

MCP server pro **Redmine** (původní projekt: ``jztan/redmine-mcp-server``):
projekty, úkoly, vykazování času, wiki, verze a soubory. Doprovodný balíček:
``mcprack-mcp-server-redmine``. Program: ``/usr/bin/mcp-server-redmine``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-redmine

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``REDMINE_URL``
     - ano
     - Základní URL Redmine
   * - ``REDMINE_API_KEY``
     - ano
     - API klíč (režim ověřování legacy; úložiště tajemství). Případně
       ``REDMINE_USERNAME`` + ``REDMINE_PASSWORD``
   * - ``REDMINE_AUTH_MODE``
     - ne
     - ``legacy`` (výchozí), ``legacy-per-user``, ``oauth``, ``oauth-proxy``
       nebo ``api-key-login``
   * - ``REDMINE_MCP_READ_ONLY``
     - ne
     - Ve výchozím stavu ``false``; ``true`` zablokuje všechny nástroje pro
       vytváření, úpravy a mazání
   * - ``REDMINE_MCP_ALLOW_TOOLS``
     - ne
     - Zpřístupnit jen tyto nástroje (oddělené čárkou)
   * - ``REDMINE_MCP_TRANSPORT``
     - ne
     - Doprovodný balíček nastavuje ``stdio``

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-redmine
   sudo mcprack server edit mcp-server-redmine --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-redmine <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: zápisy zablokujete nastavením
``REDMINE_MCP_READ_ONLY=true``; doprovodný balíček ho nenastavuje.

Nástroje
--------

- Čtecí a zápisové nástroje pro úkoly, projekty, vykázaný čas, stránky wiki,
  verze, vazby a soubory (79 nástrojů). Jejich seznam je v README původního
  projektu.
