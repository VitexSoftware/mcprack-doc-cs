mcp-server-cc-token-saver
=========================

.. image:: /_static/logos/cc-token-saver.png
   :alt: cc-token-saver logo
   :width: 96px
   :align: right

MCP server, který **deleguje jednoduché úlohy na lokální LLM** (jakýkoli endpoint
kompatibilní s OpenAI, například Ollama nebo LM Studio), takže cloudový asistent
spotřebuje méně tokenů. Doprovodný balíček:
``mcprack-mcp-server-cc-token-saver``. Program:
``/usr/bin/mcp-server-cc-token-saver``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-cc-token-saver

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``OPENAI_BASE_URL``
     - ne
     - Základní URL API kompatibilního s OpenAI (výchozí
       ``http://localhost:1234/v1``)
   * - ``OPENAI_API_KEY``
     - ne
     - Klíč posílaný na endpoint (výchozí ``none``; obvykle se ignoruje; úložiště
       tajemství)
   * - ``LOCAL_MODEL_NAME``
     - ne
     - Požadovaný model (výchozí ``qwen2.5-7b-instruct``)
   * - ``LOCAL_LLM_TEMPERATURE``
     - ne
     - Teplota vzorkování (výchozí ``0.7``)
   * - ``LOCAL_LLM_MAX_TOKENS``
     - ne
     - Nejvyšší počet tokenů v odpovědi (výchozí ``-1``, bez omezení)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-cc-token-saver
   sudo mcprack server edit mcp-server-cc-token-saver --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-cc-token-saver <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: všechny nástroje se jen dotazují lokálního modelu; žádný
nemění nic mimo.

Nástroje
--------

- ``query_local_llm``, ``query_local_llm_with_context``,
  ``list_available_models``, ``switch_model``, ``summarize_text``,
  ``generate_commit_message``, ``generate_unit_tests``, ``explain_code``,
  ``translate_text``.
