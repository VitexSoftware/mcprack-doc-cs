mcp-server-twitter
==================

.. image:: /_static/logos/twitter.png
   :alt: twitter logo
   :width: 96px
   :align: right

MCP server pro **X (Twitter)** přes API v2: vyhledávání, časové osy, uživatelé,
sledující, zmínky, publikování, lajky a záložky. Doprovodný balíček:
``mcprack-mcp-server-twitter``. Program: ``/usr/bin/mcp-server-twitter``.

Fork projektu `rafaljanicki/x-twitter-mcp-server
<https://github.com/rafaljanicki/x-twitter-mcp-server>`_ (MIT).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-twitter

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``TWITTER_BEARER_TOKEN``
     - pro čtení
     - Bearer token aplikace (úložiště tajemství)
   * - ``TWITTER_API_KEY`` / ``TWITTER_API_SECRET`` /
       ``TWITTER_ACCESS_TOKEN`` / ``TWITTER_ACCESS_TOKEN_SECRET``
     - pro publikování
     - Údaje OAuth 1.0a (úložiště tajemství)
   * - ``TWITTER_OAUTH2_USER_ACCESS_TOKEN``
     - záložky
     - Uživatelský token OAuth 2.0 se scopes pro záložky
   * - ``TWITTER_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) skryje nástroje pro
       publikování, lajky a záložky
   * - ``TWITTER_MEDIA_DIR``
     - ne
     - Složka, ze které smí ``post_tweet`` číst obrázky

Nastaven musí být buď bearer token, nebo čtveřice údajů OAuth 1.0a.

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-twitter
   sudo mcprack server edit mcp-server-twitter \
       --add-secret-key TWITTER_BEARER_TOKEN --allow-user-override
   sudo mcprack secret set mcp-server-twitter TWITTER_BEARER_TOKEN

Režim jen pro čtení: doprovodný balíček nastavuje ``TWITTER_READ_ONLY=true``.

Nástroje
--------

24 nástrojů (názvy z původního projektu beze změny). Některé funkce API X vyžadují
placenou úroveň přístupu; API to hlásí jako chybu.
