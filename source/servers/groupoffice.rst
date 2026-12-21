mcp-server-groupoffice
======================

.. image:: /_static/logos/groupoffice.png
   :alt: groupoffice logo
   :width: 96px
   :align: right

MCP server pro groupware **GroupOffice** postavený na FastMCP. Komunikuje
s dávkovým RPC API GroupOffice ve stylu JMAP. Doprovodný balíček:
``mcprack-mcp-server-groupoffice``. Program:
``/usr/bin/mcp-server-groupoffice`` (``groupoffice-mcp-server`` je alias).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-groupoffice

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 12 12 46

   * - Proměnná
     - Povinná
     - Výchozí
     - Význam
   * - ``GROUPOFFICE_URL``
     - ano
     -
     - Základní URL vaší instance GroupOffice
   * - ``GROUPOFFICE_API_TOKEN``
     - ano
     -
     - Bearer token z *System Settings → API Keys* (vyžaduje komunitní modul
       „API key generator“)
   * - ``GROUPOFFICE_READONLY``
     - ne
     - ``true``
     - Dokud je true, měnící nástroje se odmítají
   * - ``GROUPOFFICE_VERIFY_SSL``
     - ne
     - ``true``
     - Ověřovat TLS certifikáty
   * - ``GROUPOFFICE_TIMEOUT``, ``GROUPOFFICE_MAX_RETRIES``
     - ne
     - 30 s, 3
     - Časový limit požadavku a počet opakování na úrovni spojení
   * - ``GROUPOFFICE_DEBUG``
     - ne
     - ``false``
     - Ladicí logování

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-groupoffice \
       --set-env GROUPOFFICE_URL=https://groupoffice.example.com \
       --add-secret-key GROUPOFFICE_API_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-groupoffice GROUPOFFICE_API_TOKEN

``GROUPOFFICE_API_TOKEN`` ukládejte do úložiště tajemství. Protože token určuje
uživatele GroupOffice, přepsání po uživatelích dá každému jeho vlastní pohled na
kontakty, kalendáře a úkoly.

Nástroje
--------

Asi 80 nástrojů nad hlavními entitami GroupOffice — Contacts, Calendars, Tasks,
Notes, Projects, Comments, History, Users a další — podle jednoho vzoru pro každou
entitu: ``query_*``, ``get_*``, ``list_*``, ``create_*``, ``update_*``,
``delete_*`` a pro soubory ``upload_*`` a ``download_*``. Vytváření, úpravy,
mazání a nahrávání vyžadují ``GROUPOFFICE_READONLY=false``.
