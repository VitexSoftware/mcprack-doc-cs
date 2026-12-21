mcp-server-mastodon
===================

.. image:: /_static/logos/mastodon.png
   :alt: mastodon logo
   :width: 96px
   :align: right

MCP server pro sociální síť **Mastodon**. Doprovodný balíček:
``mcprack-mcp-server-mastodon``. Program: ``/usr/bin/mcp-server-mastodon``
(``mastodon-mcp`` je alias).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-mastodon

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 12 14 44

   * - Proměnná
     - Povinná
     - Výchozí
     - Význam
   * - ``MASTODON_INSTANCE``
     - ano
     -
     - URL instance (``https://mastodon.social`` nebo jen ``mastodon.social``)
   * - ``MASTODON_ACCESS_TOKEN``
     - ano
     -
     - Přístupový token OAuth účtu
   * - ``READ_ONLY``
     - ne
     - ``true``
     - Vypíná všechny zápisové operace
   * - ``MASTODON_MCP_TRANSPORT``
     - ne
     - ``stdio``
     - ``stdio`` nebo ``streamable-http``; pod mcprackem je to ``stdio``

``MASTODON_ACCESS_TOKEN`` ponechte v úložišti tajemství. Povolte uživatelům ho
přepsat, aby lidé publikovali sami za sebe; se sdíleným účtem jdou všechny
příspěvky z jednoho profilu.

.. code-block:: bash

   sudo mcprack secret set mcp-server-mastodon MASTODON_ACCESS_TOKEN

Nástroje
--------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Skupina
     - Příklady
   * - Časové osy
     - ``timeline_home``, ``timeline_local``, ``timeline_public``,
       ``timeline_hashtag``
   * - Příspěvky
     - ``status_get``, ``status_context``, ``status_post``, ``status_delete``,
       ``status_favourite``, ``status_reblog``, ``status_bookmark`` a jejich
       opačné akce
   * - Účty a vazby mezi nimi
     - ``account_get``, ``account_search``, ``account_follow``, ``account_block``,
       ``account_mute``, ``account_relationships``, ``account_update``
   * - Oznámení, seznamy, hledání
     - ``notifications_get``, ``notifications_clear``, ``list_create``,
       ``list_accounts_add``, ``search``
   * - Objevování
     - ``trending_tags``, ``trending_statuses``, ``trending_links``, ``directory``
   * - Média a ankety
     - ``media_post``, ``poll_vote``

Vše, co něco mění (publikování, sledování, mazání, úprava profilu), se odmítá,
dokud je ``READ_ONLY`` nastaveno na ``true``.
