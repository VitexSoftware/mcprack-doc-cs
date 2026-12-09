mcp-server-ipex
===============

Služba MCP pro B2B API VoIP/mobile IPEX: zákazníci, čísla, volání a faktury. Doprovodný balíček: ``mcprack-mcp-server-ipex``. Binární: ``/usr/bin/mcp-server-ipex``.
Konfigurace
- Proměnná

.. code-block:: bash

   sudo apt install mcprack-mcp-server-ipex

Požadovaná
----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``IPEX_LOGIN``
     - yes
     - REST API user name
   * - ``IPEX_PASSWORD``
     - yes
     - REST API password (secret store)
   * - ``IPEX_URL``
     - no
     - API base URL
   * - ``IPEX_VERIFY_SSL``
     - no
     - Verify the server TLS certificate
   * - ``IPEX_READ_ONLY``
     - no
     - ``true`` (companion default) hides credit, SMS and customer updates
   * - ``IPEX_MAX_RESPONSE_CHARS``
     - no
     - Truncate long tool answers

Nástroje

.. code-block:: bash

   sudo mcprack server show mcp-server-ipex
   sudo mcprack server edit mcp-server-ipex \
       --set-env IPEX_LOGIN=api-user \
       --add-secret-key IPEX_PASSWORD --allow-user-override
   sudo mcprack secret set mcp-server-ipex IPEX_PASSWORD

Dotazovací nástroje pro zákazníka, číslo, volání a fakturu; nástroje pro úpravy (kredity, SMS, aktualizace zákazníků) vyžadují zrušení chování čtení pouze.

Tools
-----

Customer, number, call and invoice queries; write tools (credit, SMS, customer
updates) require turning read-only off.
