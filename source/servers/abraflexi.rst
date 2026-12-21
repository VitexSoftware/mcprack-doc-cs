mcp-server-abraflexi
====================

.. image:: /_static/logos/abraflexi.png
   :alt: abraflexi logo
   :width: 96px
   :align: right

MCP server pro ERP **AbraFlexi** postavený na FastMCP a ``python-abraflexi``.
Doprovodný balíček: ``mcprack-mcp-server-abraflexi``. Program:
``/usr/bin/mcp-server-abraflexi`` (``abraflexi-mcp`` je zastaralý alias).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-abraflexi

Jedna instance serveru je po celou dobu běhu vázána na **právě jednu firmu
v AbraFlexi**. Kterou firmu a URL běžící server používá, zjistíte nástrojem
``server_info``; hlavní nástroje pro čtení záznamů je vracejí v bloku
``_context``. Pro více firem zaregistrujte více položek téhož serveru s různými
proměnnými (:doc:`../howto/register-server`).

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Proměnná
     - Význam
   * - ``ABRAFLEXI_URL``
     - Základní URL serveru AbraFlexi
   * - ``ABRAFLEXI_COMPANY``
     - Firma (účetní jednotka), se kterou se pracuje
   * - ``ABRAFLEXI_LOGIN``, ``ABRAFLEXI_PASSWORD``
     - Přihlašovací údaje; místo hesla lze použít ``ABRAFLEXI_AUTHSESSID``
   * - ``READ_ONLY``
     - Ve výchozím stavu ``true``; ``false`` povolí nástroje pro vytváření,
       úpravy a mazání
   * - ``ABRAFLEXI_TIMEOUT``
     - Časový limit požadavku
   * - ``ABRAFLEXI_MCP_TRANSPORT`` a ``..._HOST``, ``..._PORT``
     - Jen pro samostatný běh serveru přes streamable HTTP; mcprack vždy používá
       ``stdio``

Běžné hodnoty uveďte v registraci a heslo ponechte v úložišti tajemství:

.. code-block:: bash

   sudo mcprack server edit mcp-server-abraflexi \
       --set-env ABRAFLEXI_URL=https://abraflexi.example.com:5434 \
       --set-env ABRAFLEXI_COMPANY=mycompany \
       --set-env ABRAFLEXI_LOGIN=winstrom \
       --add-secret-key ABRAFLEXI_PASSWORD --allow-user-override
   sudo mcprack secret set mcp-server-abraflexi ABRAFLEXI_PASSWORD

Povolte uživatelům přepsat ``ABRAFLEXI_LOGIN`` a ``ABRAFLEXI_PASSWORD``, aby
každý pracoval pod vlastním účtem v AbraFlexi
(:doc:`../concepts/access-control`).

Nástroje
--------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Skupina
     - Příklady
   * - Identita
     - ``server_info``
   * - Faktury
     - ``invoice_issued_get/create/update/delete``, ``invoice_received_get/create``
   * - Logika vydaných faktur
     - ``invoice_issued_match_payment``, ``..._cash_payment``, ``..._deduct_advance``,
       ``..._deduct_zdd``, ``..._link_zdd``, ``..._unlink_zdd``, ``..._overdue_days``,
       ``..._get_email``, ``..._get_recipients``
   * - Kontakty, produkty, banka
     - ``contact_*``, ``product_*``, ``bank_transaction_get/create``
   * - Obecný přístup k evidencím
     - ``evidence_list``, ``evidence_get``, ``evidence_create/update/delete``,
       přílohy, štítky, sestavy, zamykání, hromadná úprava, dávkové vkládání a
       úpravy
   * - Sledování změn a webhooky
     - ``changes_enable/disable/get/status``,
       ``webhook_register/list/get/retry/unregister``
   * - Firma
     - ``company_create`` (vyžaduje práva správce serveru v REST)

Dokud je ``READ_ONLY`` nastaveno na ``true``, zápisy se odmítají.
