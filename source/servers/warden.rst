mcp-server-warden
=================

.. image:: /_static/logos/warden.png
   :alt: warden logo
   :width: 96px
   :align: right

MCP server pro **Vaultwarden / Bitwarden** přes Bitwarden CLI (``bw``): položky,
kódy TOTP, poznámky, složky, organizace a Sends. Doprovodný balíček:
``mcprack-mcp-server-warden``. Program: ``/usr/bin/warden-mcp``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-warden

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``READONLY / KEYCHAIN_READONLY``
     - ne
     - Ve výchozím stavu ``true``; skryje a odmítá měnící nástroje
   * - ``KEYCHAIN_BW_HOME_ROOT``
     - ne
     - Kořen pro stav ``bw`` jednotlivých profilů (výchozí
       ``${HOME}/bw-profiles``)
   * - ``KEYCHAIN_SYNC_ON_WRITE``
     - ne
     - Před zápisem spustit ``bw sync`` (výchozí ``true``)
   * - ``TOOL_PREFIX``
     - ne
     - Veřejný jmenný prostor nástrojů (výchozí ``keychain``)
   * - ``WARDEN_MCP_STDIO``
     - ne
     - Vynutit režim stdio (mcprack potřebuje stdio)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-warden
   sudo mcprack server edit mcp-server-warden --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-warden <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: je výchozí. Přihlašovací údaje k trezoru pocházejí ze stavu
profilu ``bw``, ne z tohoto záznamu v katalogu.

Nástroje
--------

- Nástroje se jmenují ``keychain_*`` (například ``keychain_status``,
  ``keychain_sync``) a navíc jsou tu nástroje pro hledání, čtení a – po zapnutí
  zápisů – vytváření, úpravy a přesouvání.

.. warning::

   Tento server předává asistentovi tajemství z trezoru. Omezte ho na vyhrazený
   trezor nebo kolekci a ponechte ho jen pro čtení.
