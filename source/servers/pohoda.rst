mcp-server-pohoda
=================

.. image:: /_static/logos/pohoda.png
   :alt: pohoda logo
   :width: 96px
   :align: right

MCP server pro účetnictví **Stormware Pohoda** přes XML API mServeru: faktury,
objednávky, zásoby a kontakty. Doprovodný balíček: ``mcprack-mcp-server-pohoda``.
Program: ``/usr/bin/mcp-server-pohoda``.

Balíček PHP vycházející z forku `dg/pohoda-mcp
<https://github.com/dg/pohoda-mcp>`_.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-pohoda

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``POHODA_URL``
     - ano
     - URL mServeru (například ``http://127.0.0.1:444``)
   * - ``POHODA_ICO``
     - ano
     - IČO účetní jednotky
   * - ``POHODA_USERNAME``
     - ano
     - Uživatelské jméno mServeru
   * - ``POHODA_PASSWORD``
     - ano
     - Heslo mServeru (úložiště tajemství)
   * - ``POHODA_READ_ONLY``
     - ne
     - Jen čtení, pokud není ``false`` / ``0`` / ``no`` / ``off`` (výchozí
       v doprovodném balíčku ``true``)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-pohoda
   sudo mcprack server edit mcp-server-pohoda \
       --set-env POHODA_URL=http://127.0.0.1:444 \
       --set-env POHODA_ICO=12345678 \
       --set-env POHODA_USERNAME=Admin \
       --add-secret-key POHODA_PASSWORD
   sudo mcprack secret set mcp-server-pohoda POHODA_PASSWORD

Režim jen pro čtení: zápisové nástroje se neregistrují, dokud nenastavíte
``POHODA_READ_ONLY=false``.

Nástroje
--------

Čtení a (po zapnutí) i zápis dokladů a zásob v Pohodě přes mServer.
