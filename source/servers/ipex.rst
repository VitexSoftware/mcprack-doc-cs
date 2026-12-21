mcp-server-ipex
===============

.. image:: /_static/logos/ipex.png
   :alt: ipex logo
   :width: 96px
   :align: right

MCP server pro **IPEX** B2B API pro VoIP a mobilní služby: zákazníci, čísla,
hovory a faktury. Doprovodný balíček: ``mcprack-mcp-server-ipex``. Program:
``/usr/bin/mcp-server-ipex``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-ipex

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``IPEX_LOGIN``
     - ano
     - Uživatelské jméno k REST API
   * - ``IPEX_PASSWORD``
     - ano
     - Heslo k REST API (úložiště tajemství)
   * - ``IPEX_URL``
     - ne
     - Základní URL API
   * - ``IPEX_VERIFY_SSL``
     - ne
     - Ověřovat TLS certifikát serveru
   * - ``IPEX_READ_ONLY``
     - ne
     - ``true`` (výchozí v doprovodném balíčku) skryje úpravy kreditu, SMS a
       zákazníků
   * - ``IPEX_MAX_RESPONSE_CHARS``
     - ne
     - Zkracování dlouhých odpovědí nástrojů

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-ipex
   sudo mcprack server edit mcp-server-ipex \
       --set-env IPEX_LOGIN=api-user \
       --add-secret-key IPEX_PASSWORD --allow-user-override
   sudo mcprack secret set mcp-server-ipex IPEX_PASSWORD

Režim jen pro čtení: měnící nástroje zůstávají vypnuté, dokud nenastavíte
``IPEX_READ_ONLY=false``.

Nástroje
--------

Dotazy na zákazníky, čísla, hovory a faktury; zápisové nástroje (kredit, SMS,
úpravy zákazníků) vyžadují vypnutí režimu jen pro čtení.
