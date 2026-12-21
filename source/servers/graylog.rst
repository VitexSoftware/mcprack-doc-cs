mcp-server-graylog
==================

.. image:: /_static/logos/graylog.png
   :alt: graylog logo
   :width: 96px
   :align: right

MCP server pro správu logů v **Graylogu**. Běží v jednom ze dvou režimů:
``bridge`` přeposílá na experimentální vestavěný MCP endpoint (``/api/mcp``)
Graylogu 7.1+, ``api`` poskytuje pevnou sadu nástrojů REST jen pro čtení.
Doprovodný balíček: ``mcprack-mcp-server-graylog``. Program:
``/usr/bin/mcp-server-graylog``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-graylog

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 28 12 60

   * - Proměnná
     - Povinná
     - Význam
   * - ``GRAYLOG_MODE``
     - ne
     - ``bridge`` (výchozí) nebo ``api``
   * - ``GRAYLOG_URL``
     - ne
     - Základní URL Graylogu (výchozí ``http://127.0.0.1:9000``; koncové ``/api``
       se odstraní)
   * - ``GRAYLOG_API_TOKEN``
     - ano
     - API token Graylogu (úložiště tajemství); jako alias se přijímá
       ``GRAYLOG_TOKEN``
   * - ``GRAYLOG_READ_ONLY``
     - ne
     - Ve výchozím stavu ``true``; v režimu bridge skryje nástroje, které nejsou
       jen pro čtení (režim API jen čte vždy)
   * - ``GRAYLOG_TIMEOUT``, ``GRAYLOG_MAX_CHARS``
     - ne
     - Sekundy na požadavek (30) a limit zkrácení výstupu (100000)
   * - ``GRAYLOG_VERIFY_TLS``
     - ne
     - Ve výchozím stavu ``true``; ověřuje certifikát Graylogu

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-graylog \
       --set-env GRAYLOG_URL=https://graylog.example.com \
       --set-env GRAYLOG_MODE=api \
       --add-secret-key GRAYLOG_API_TOKEN
   sudo mcprack secret set mcp-server-graylog GRAYLOG_API_TOKEN

Nástroje
--------

- Režim API (vše jen pro čtení): ``server_info``, ``stream_list``,
  ``stream_get``, ``search_messages``, ``field_list``.
- Režim bridge: nástroje, které zveřejňuje sám Graylog. Měnící zůstávají skryté,
  dokud nenastavíte ``GRAYLOG_READ_ONLY=false``.

.. note::

   Nemáte-li na Graylogu zapnutý vestavěný MCP endpoint, použijte raději
   ``GRAYLOG_MODE=api``. Vyhledávání zadávejte s dotazem Lucene a krátkým časovým
   oknem.
