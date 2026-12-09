MCP server pro LinkedIn
=======================

Služba MCP, která přes vaši vlastní prohlížečový session prochází **LinkedInem**: profily, firmy, pracovní nabídky, box zpráv a žádosti o spojení. Doprovodný balíček: ``stickerdaniel/linkedin-mcp-server``. Binář: ``mcprack-mcp-server-linkedin``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-linkedin

Configuration
-------------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``(browser profile)``
     - yes
     - Log in once with ``mcp-server-linkedin --login``; the session is stored in the server's browser profile

sudo mcprack secret set mcp-server-linkedin <TAHEJE_PROMENNA>

.. code-block:: bash

   sudo mcprack server show mcp-server-linkedin
   sudo mcprack server edit mcp-server-linkedin --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-linkedin <SECRET_VARIABLE>

Nahraďte ``<SECRET_VARIABLE>`` proměnnou tajné hodnoty z tabulky.

Pouze čtení: Server upstream nemá přepnutí na čtení. Nástroje jako ``send_message`` a ``connect_with_person`` působí na svůj účet.

Nástroje
--------

- Profily a firmy: ``get_person_profile``, ``get_my_profile``, ``get_company_profile``, ``get_company_posts``, ``get_company_employees``, ``search_companies``.
- Pracovní nabídky: ``search_jobs``, ``get_saved_jobs``.
- Zprávy (působí na svůj účet): ``get_inbox``, ``get_conversation``, ``search_conversations``, ``send_message``, ``connect_with_person``.

.. warning::

   Scraping may breach LinkedIn's terms and can get an account restricted. The project is not affiliated with LinkedIn.
