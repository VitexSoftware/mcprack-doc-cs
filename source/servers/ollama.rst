mcp-server-ollama
=================

.. image:: /_static/logos/ollama.png
   :alt: ollama logo
   :width: 96px
   :align: right

MCP server, který zpřístupňuje místní modely **Ollama** jako nástroje:
list/show/ps, chat, generování, embeddingy, pull/delete a volitelně zapínaný
nástroj pro spouštění kódu. Doprovodný balíček: ``mcprack-mcp-server-ollama``.
Program: ``/usr/bin/mcp-server-ollama``.

Zabalený fork projektu `pblagoje/mcp-ollama-python
<https://github.com/pblagoje/mcp-ollama-python>`_.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-ollama

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``OLLAMA_HOST``
     - ne
     - URL Ollamy (výchozí ``http://localhost:11434``)
   * - ``OLLAMA_API_KEY``
     - ne
     - API klíč pro vzdálený nebo cloudový endpoint Ollamy (úložiště
       tajemství)
   * - ``OLLAMA_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) skryje pull, delete a execute
   * - ``OLLAMA_EXECUTE_ENABLED``
     - ne
     - Výslovné zapnutí nástroje pro spouštění kódu
   * - ``OLLAMA_ALLOW_REMOTE_HOST``
     - ne
     - Povolit, aby ``OLLAMA_HOST`` mířil mimo loopback

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-ollama
   sudo mcprack server edit mcp-server-ollama \
       --set-env OLLAMA_HOST=http://127.0.0.1:11434

Režim jen pro čtení: doprovodný balíček nastavuje ``OLLAMA_READ_ONLY=true``.

Nástroje
--------

Výpis modelů, chat, generování a embeddingy zůstávají v režimu jen pro čtení
dostupné; pull, delete a execute vyžadují jeho vypnutí (a u execute ještě výslovné
zapnutí tohoto nástroje).
