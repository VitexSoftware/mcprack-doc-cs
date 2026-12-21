mcp-server-facebook
===================

.. image:: /_static/logos/facebook.png
   :alt: facebook logo
   :width: 96px
   :align: right

MCP server pro **facebookovou stránku**: příspěvky, komentáře, plánování a
odpovědi v Messengeru. Doprovodný balíček: ``mcprack-mcp-server-facebook``.
Program: ``/usr/bin/mcp-server-facebook``.

Fork projektu `HagaiHen/facebook-mcp-server
<https://github.com/HagaiHen/facebook-mcp-server>`_ (MIT).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-facebook

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``FACEBOOK_ACCESS_TOKEN``
     - ano
     - Přístupový token stránky (úložiště tajemství)
   * - ``FACEBOOK_PAGE_ID``
     - ano
     - Číselné id stránky
   * - ``FACEBOOK_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) neregistruje nástroje pro
       publikování, úpravy a mazání
   * - ``FACEBOOK_API_VERSION``
     - ne
     - Verze Graph API (výchozí ``v22.0``)
   * - ``FACEBOOK_TIMEOUT`` / ``FACEBOOK_MAX_CHARS`` / ``FACEBOOK_BULK_MAX``
     - ne
     - Limity požadavků a odpovědí

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-facebook
   sudo mcprack server edit mcp-server-facebook \
       --set-env FACEBOOK_PAGE_ID=1234567890 \
       --add-secret-key FACEBOOK_ACCESS_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-facebook FACEBOOK_ACCESS_TOKEN

Režim jen pro čtení: doprovodný balíček nastavuje ``FACEBOOK_READ_ONLY=true``.

Nástroje
--------

40 nástrojů (názvy z původního projektu beze změny). Čtecí nástroje vypisují
příspěvky a komentáře; zápisové publikují, plánují, odpovídají, skrývají nebo
mažou a zůstávají vypnuté, dokud režim jen pro čtení nevypnete.
