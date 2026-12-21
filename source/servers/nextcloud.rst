mcp-server-nextcloud
====================

.. image:: /_static/logos/nextcloud.png
   :alt: nextcloud logo
   :width: 96px
   :align: right

MCP server pro **Nextcloud**: poznámky, kalendář, kontakty, soubory (WebDAV),
Deck, Talk, pošta, novinky, Collectives a sdílení. Doprovodný balíček:
``mcprack-mcp-server-nextcloud``. Program: ``/usr/bin/mcp-server-nextcloud``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-nextcloud

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``NEXTCLOUD_HOST``
     - ano
     - Základní URL Nextcloudu
   * - ``NEXTCLOUD_USERNAME``
     - ano
     - Uživatel Nextcloudu (režim základního ověření)
   * - ``NEXTCLOUD_PASSWORD``
     - ano
     - Heslo aplikace (úložiště tajemství; režim základního ověření)
   * - ``NEXTCLOUD_VERIFY_SSL, NEXTCLOUD_CA_BUNDLE``
     - ne
     - Ověřování certifikátu a vlastní sada certifikačních autorit
   * - ``NEXTCLOUD_OIDC_CLIENT_ID, _CLIENT_SECRET, _SCOPES``
     - ne
     - Ověřování OIDC místo základního (tajemství patří do úložiště
       tajemství)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-nextcloud
   sudo mcprack server edit mcp-server-nextcloud --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-nextcloud <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: původní server nemá jediný společný přepínač; viz jeho
README a ``server.json``. Použijte heslo aplikace u účtu s omezenými právy.

Nástroje
--------

- Skupiny nástrojů: ``nc_notes_*``, ``nc_calendar_*``, ``nc_contacts_*``,
  ``nc_webdav_*``, ``nc_share_*``, ``nc_mail_*``, ``nc_news_*``, ``deck_*``,
  ``talk_*``, ``collectives_*``, ``nc_shopping_list_*``.
