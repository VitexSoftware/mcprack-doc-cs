mcp-server-wazuh
================

.. image:: /_static/logos/wazuh.png
   :alt: wazuh logo
   :width: 96px
   :align: right

MCP server pro **Wazuh 5**. Čte API manageru (port 55000: agenti, skupiny,
cluster, MITRE) a indexer (port 9200: události, nálezy, stav zranitelností).
Doprovodný balíček: ``mcprack-mcp-server-wazuh``. Program:
``/usr/bin/mcp-server-wazuh``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-wazuh

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 12 58

   * - Proměnná
     - Povinná
     - Význam
   * - ``WAZUH_API_URL``
     - ne
     - Základní URL API manageru (výchozí ``https://127.0.0.1:55000``)
   * - ``WAZUH_API_USER``
     - ano
     - Uživatel API manageru (úložiště tajemství); vymění se za krátkodobý JWT
   * - ``WAZUH_API_PASSWORD``
     - ano
     - Heslo k API manageru (úložiště tajemství)
   * - ``WAZUH_INDEXER_URL``
     - ne
     - URL indexeru (výchozí ``https://127.0.0.1:9200``)
   * - ``WAZUH_INDEXER_USER``, ``WAZUH_INDEXER_PASSWORD``
     - ne
     - Přihlašovací údaje k indexeru (úložiště tajemství); potřebují je jen tři
       nástroje ``search_*``
   * - ``WAZUH_READ_ONLY``
     - ne
     - Ve výchozím stavu ``true``; ``false`` zaregistruje ``restart_agents``
   * - ``WAZUH_VERIFY_TLS``
     - ne
     - Ve výchozím stavu ``true``; ověřuje certifikáty manageru i indexeru
   * - ``WAZUH_TIMEOUT``, ``WAZUH_MAX_CHARS``
     - ne
     - Sekundy na požadavek (30) a limit zkrácení výstupu (100000)

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-wazuh \
       --set-env WAZUH_API_URL=https://wazuh.example.com:55000 \
       --set-env WAZUH_INDEXER_URL=https://wazuh.example.com:9200 \
       --add-secret-key WAZUH_API_USER --add-secret-key WAZUH_API_PASSWORD \
       --add-secret-key WAZUH_INDEXER_USER --add-secret-key WAZUH_INDEXER_PASSWORD
   sudo mcprack secret set mcp-server-wazuh WAZUH_API_USER
   sudo mcprack secret set mcp-server-wazuh WAZUH_API_PASSWORD

Nástroje
--------

- Jen čtení: ``get_api_info``, ``list_agents``, ``get_agent``,
  ``get_agents_summary``, ``list_groups``, ``get_cluster_status``,
  ``list_cluster_nodes``, ``search_mitre``, ``search_events``,
  ``search_findings``, ``search_vulnerabilities``.
- Měnící (vyžadují ``WAZUH_READ_ONLY=false``): ``restart_agents``.

.. warning::

   ``restart_agents`` přeruší běh agentů na monitorovaných hostitelích. Ponechte
   ``WAZUH_READ_ONLY=true``, pokud uživatel restarty výslovně nepotřebuje.
