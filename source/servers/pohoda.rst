MCP server pro **Stormware Pohoda** účetnictví prostřednictvím mServer XML API:
===============================================================================

faktury, objednávky, zásoby a kontakty. Současný balíček:
``mcprack-mcp-server-pohoda``. Binář: ``/usr/bin/mcp-server-pohoda``.
PHP balíček větvky `dg/pohoda-mcp <https://github.com/dg/pohoda-mcp>`_.

Konfigurace

.. code-block:: bash

   sudo apt install mcprack-mcp-server-pohoda

Configuration
-------------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Variable
     - Required
     - Meaning
   * - ``POHODA_URL``
     - yes
     - mServer URL (for example ``http://127.0.0.1:444``)
   * - ``POHODA_ICO``
     - yes
     - IČO of the accounting unit
   * - ``POHODA_USERNAME``
     - yes
     - mServer user name
   * - ``POHODA_PASSWORD``
     - yes
     - mServer password (secret store)
   * - ``POHODA_READ_ONLY``
     - no
     - Read-only unless ``false`` / ``0`` / ``no`` / ``off`` (companion default ``true``)

Chování v režimu čtení: nástroje pro zápis nejsou registrovány, dokud není nastaveno ``POHODA_READ_ONLY=false``.

.. code-block:: bash

   sudo mcprack server show mcp-server-pohoda
   sudo mcprack server edit mcp-server-pohoda \
       --set-env POHODA_URL=http://127.0.0.1:444 \
       --set-env POHODA_ICO=12345678 \
       --set-env POHODA_USERNAME=Admin \
       --add-secret-key POHODA_PASSWORD
   sudo mcprack secret set mcp-server-pohoda POHODA_PASSWORD

Nástroje

Čtecí a (pokud povoleno) zápisový přístup k dokumentům a zásobám Pohody prostřednictvím mServeru.
-------------------------------------------------------------------------------------------------

Read and (when enabled) write access to Pohoda documents and stock through
mServer.
