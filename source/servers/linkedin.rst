mcp-server-linkedin
===================

.. image:: /_static/logos/linkedin.png
   :alt: linkedin logo
   :width: 96px
   :align: right

MCP server, který čte **LinkedIn** přes vaši vlastní relaci v prohlížeči
(původní projekt: ``stickerdaniel/linkedin-mcp-server``): profily, firmy,
pracovní nabídky, doručené zprávy a žádosti o spojení. Doprovodný balíček:
``mcprack-mcp-server-linkedin``. Program: ``/usr/bin/mcp-server-linkedin``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-linkedin

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``(browser profile)``
     - ano
     - Jednou se přihlaste pomocí ``mcp-server-linkedin --login``; relace se uloží
       do profilu prohlížeče daného serveru

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-linkedin
   sudo mcprack server edit mcp-server-linkedin --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-linkedin <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: původní server takový přepínač nemá. Nástroje jako
``send_message`` a ``connect_with_person`` jednají z vašeho účtu.

Nástroje
--------

- Profily a firmy: ``get_person_profile``, ``get_my_profile``,
  ``get_company_profile``, ``get_company_posts``, ``get_company_employees``,
  ``search_companies``.
- Práce: ``search_jobs``, ``get_saved_jobs``.
- Zprávy (jednají z vašeho účtu): ``get_inbox``, ``get_conversation``,
  ``search_conversations``, ``send_message``, ``connect_with_person``.

.. warning::

   Stahování dat ze stránek může porušovat podmínky LinkedInu a vést k omezení
   účtu. Projekt není s LinkedInem nijak spojen.
