mcp-server-multiflexi
=====================

.. image:: /_static/logos/multiflexi.png
   :alt: multiflexi logo
   :width: 96px
   :align: right

MCP server pro API **MultiFlexi**: aplikace, úlohy, firmy, uživatelé, šablony
spuštění, přihlašovací údaje a zdroje událostí. Doprovodný balíček:
``mcprack-mcp-server-multiflexi``. Program: ``/usr/bin/mcp-server-multiflexi``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-multiflexi

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``MULTIFLEXI_HOST``
     - ano
     - URL hostitele API MultiFlexi
   * - ``MULTIFLEXI_USERNAME``
     - ano
     - Uživatelské jméno pro základní ověření
   * - ``MULTIFLEXI_PASSWORD``
     - ano
     - Heslo (úložiště tajemství)
   * - ``MULTIFLEXI_READONLY``
     - ne
     - Ve výchozím stavu ``true``; skryje všechny měnící nástroje
   * - ``MULTIFLEXI_VERIFY_SSL``
     - ne
     - Ověřovat certifikáty (výchozí ``true``)
   * - ``MULTIFLEXI_TIMEOUT, _MAX_RETRIES``
     - ne
     - Časový limit v sekundách (``30``) a počet opakování (``3``)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-multiflexi
   sudo mcprack server edit mcp-server-multiflexi --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-multiflexi <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: ve výchozím stavu zapnutý (``MULTIFLEXI_READONLY=true``).

Nástroje
--------

- Jen čtení: nástroje ``get_*`` a ``list_*`` pro aplikace, úlohy, firmy,
  uživatele, šablony spuštění, přihlašovací údaje, témata a zdroje událostí.
- Měnící (vyžadují ``MULTIFLEXI_READONLY=false``): ``create_job``,
  ``update_runtemplate``, ``update_credential``, ``set_event_rule``,
  ``delete_event_rule``, ``assign_user_to_company`` a podobné.
