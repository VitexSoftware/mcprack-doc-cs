mcp-server-invokeai
===================

.. image:: /_static/logos/invokeai.png
   :alt: invokeai logo
   :width: 96px
   :align: right

MCP server pro generování obrázků v **InvokeAI**: z textu, z obrázku a
zvětšování proti místní instanci InvokeAI. Doprovodný balíček:
``mcprack-mcp-server-invokeai``. Program: ``/usr/bin/mcp-server-invokeai``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-invokeai

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``INVOKEAI_BASE_URL``
     - ne
     - REST API InvokeAI (výchozí ``http://127.0.0.1:9090``)
   * - ``INVOKEAI_READ_ONLY``
     - ne
     - ``true`` zaregistruje jen nástroje pro čtení
   * - ``INVOKEAI_UPLOAD_ROOT``
     - ne
     - Adresáře oddělené ``:``, ze kterých smí ``img2img`` a ``upscale_image``
       číst místní soubory (výchozí ``$HOME`` a dočasný adresář)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-invokeai
   sudo mcprack server edit mcp-server-invokeai --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-invokeai <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: ``INVOKEAI_READ_ONLY=true`` skryje všechny nástroje, které
vytvářejí obrázky.

Nástroje
--------

- Jen čtení: ``list_models``, ``get_queue_status``.
- Vytvářející (nejsou idempotentní): ``generate_image``, ``img2img``,
  ``upscale_image``.
