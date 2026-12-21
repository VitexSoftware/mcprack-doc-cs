mcp-server-raynet
=================

.. image:: /_static/logos/raynet.png
   :alt: raynet logo
   :width: 96px
   :align: right

MCP server pro REST API **Raynet CRM**: obchodní případy, firmy, osoby, leady a
aktivity. 32 čtecích a 27 zápisových nástrojů. Doprovodný balíček:
``mcprack-mcp-server-raynet``. Program: ``/usr/bin/mcp-server-raynet``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-raynet

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``RAYNET_API_TOKEN``
     - ano
     - Bearer token (úložiště tajemství)
   * - ``RAYNET_BASE_URL``
     - ne
     - Základní URL API (výchozí ``https://app.raynet.cz/api/v2/``)
   * - ``RAYNET_WRITE_ENABLED``
     - ne
     - Ve výchozím stavu ``false``; ``true`` zpřístupní 27 zápisových nástrojů
   * - ``RAYNET_CACHE_TTL``
     - ne
     - Kolik sekund ukládat číselníky do mezipaměti (výchozí ``300``)
   * - ``RAYNET_MAX_CONCURRENCY``
     - ne
     - Počet souběžných požadavků (výchozí ``3``, nejvýše 3)
   * - ``RAYNET_DATE_FORMAT``
     - ne
     - ``native`` nebo ``iso8601``

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-raynet
   sudo mcprack server edit mcp-server-raynet --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-raynet <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: platí, dokud nenastavíte ``RAYNET_WRITE_ENABLED=true``;
doprovodný balíček nastavuje ``false``.

Nástroje
--------

- Čtení: 32 nástrojů. Zápis (vyžaduje ``RAYNET_WRITE_ENABLED=true``): 27 nástrojů.
