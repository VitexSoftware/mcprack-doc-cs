mcp-server-googleoffice
=======================

.. image:: /_static/logos/googleoffice.png
   :alt: googleoffice logo
   :width: 96px
   :align: right

MCP server pro **Google Workspace** (Gmail, Calendar, Drive, Docs, Sheets,
Slides, Forms, Tasks, Contacts, Chat); původní projekt:
``taylorwilsdon/google_workspace_mcp``. Doprovodný balíček:
``mcprack-mcp-server-googleoffice``. Program:
``/usr/bin/mcp-server-googleoffice``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-googleoffice

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``GOOGLE_OAUTH_CLIENT_ID``
     - ano
     - ID klienta OAuth 2.0 (úložiště tajemství)
   * - ``GOOGLE_OAUTH_CLIENT_SECRET``
     - ano
     - Tajemství klienta OAuth 2.0 (úložiště tajemství)
   * - ``USER_GOOGLE_EMAIL``
     - ne
     - Výchozí účet Google pro volání nástrojů
   * - ``WORKSPACE_MCP_CREDENTIALS_DIR``
     - ne
     - Adresář s uloženými tokeny OAuth; použijte cestu zvlášť pro každého
       uživatele
   * - ``GOOGLE_SERVICE_ACCOUNT_KEY_JSON / _FILE``
     - ne
     - Klíč servisního účtu pro delegování v rámci celé domény
   * - ``DWD_ALLOWED_DOMAINS``
     - ne
     - Domény, jejichž uživatele smí servisní účet zastupovat
   * - ``WORKSPACE_MCP_READ_ONLY``
     - ne
     - Doprovodný balíček nastavuje ``true``: jen scopes a nástroje pro čtení
   * - ``WORKSPACE_MCP_TOOLS, _TOOL_TIER, _PERMISSIONS, _DISABLED_TOOLS``
     - ne
     - Výběr služeb a nástrojů, které se načtou

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-googleoffice
   sudo mcprack server edit mcp-server-googleoffice --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-googleoffice <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: doprovodný balíček nastavuje ``WORKSPACE_MCP_READ_ONLY=true``
a ``MCP_SINGLE_USER_MODE=1``.

Nástroje
--------

- Nástroje po jednotlivých službách Google; zúžíte je pomocí
  ``WORKSPACE_MCP_TOOLS`` nebo ``WORKSPACE_MCP_TOOL_TIER``.
