mcp-server-coinbase
===================

.. image:: /_static/logos/coinbase.png
   :alt: coinbase logo
   :width: 96px
   :align: right

MCP server pro **Coinbase Advanced Trade API**: zůstatky účtů, tržní data a
pokyny k obchodu. Balíček: ``coinbase-mcp-server``; doprovodný balíček:
``mcprack-mcp-server-coinbase``. Program: ``/usr/bin/coinbase-mcp-server``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-coinbase

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``COINBASE_API_KEY_NAME``
     - ano
     - Název API klíče Coinbase (úložiště tajemství)
   * - ``COINBASE_PRIVATE_KEY``
     - ano
     - Odpovídající soukromý klíč (úložiště tajemství)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-coinbase
   sudo mcprack server edit mcp-server-coinbase --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-coinbase <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: README žádný takový přepínač nepopisuje. Na cokoli jiného
než záměrné obchodování používejte API klíč jen pro čtení.

Nástroje
--------

- Dotazy na účty a zůstatky, tržní data a zadávání pokynů; aktuální seznam
  nástrojů najdete v README původního projektu.

.. warning::

   S platnými klíči může tento server provádět **skutečné obchody**. Vytvářejte
   API klíče s co nejužšími oprávněními, zkoušejte s klíčem, který nemůže
   obchodovat, a nikdy nenechávejte asistenta obchodovat bez dozoru.
