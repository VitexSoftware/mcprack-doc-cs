mcp-server-librenms
===================

.. image:: /_static/logos/librenms.png
   :alt: librenms logo
   :width: 96px
   :align: right

MCP server pro monitoring sítě **LibreNMS** (113 nástrojů): zařízení, porty,
upozornění, inventář, lokality, služby, logy, grafy, účtování, pollery a
konfigurace z Oxidized. Jde o fork projektu `mhajder/librenms-mcp
<https://github.com/mhajder/librenms-mcp>`_ 1.13.0. Doprovodný balíček:
``mcprack-mcp-server-librenms``. Program: ``/usr/bin/mcp-server-librenms``
(``librenms-mcp`` je symbolický odkaz kvůli kompatibilitě).

.. code-block:: bash

   sudo apt install mcprack-mcp-server-librenms

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 28 12 60

   * - Proměnná
     - Povinná
     - Význam
   * - ``LIBRENMS_URL``
     - ano
     - Základní URL LibreNMS, např. ``https://librenms.example.com``
   * - ``LIBRENMS_TOKEN``
     - ano
     - API token LibreNMS (úložiště tajemství)
   * - ``READ_ONLY_MODE``
     - ne
     - Doprovodný balíček nastavuje ``true``; zaregistruje se jen 76 nástrojů pro
       čtení. Ostatní zapne ``false``
   * - ``LIBRENMS_VERIFY_SSL``, ``LIBRENMS_TIMEOUT``
     - ne
     - Ověřování TLS certifikátu (``true``) a časový limit požadavku
   * - ``DISABLED_TAGS``
     - ne
     - Štítky nástrojů ke skrytí, oddělené čárkou

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-librenms \
       --set-env LIBRENMS_URL=https://librenms.example.com \
       --add-secret-key LIBRENMS_TOKEN
   sudo mcprack secret set mcp-server-librenms LIBRENMS_TOKEN

Nástroje
--------

Nástroje pro čtení (například ``alerts_get``, ``alert_get_by_id``, dotazy na
zařízení, porty, inventář, logy a grafy) jsou dostupné vždy. Měnící nástroje
(vytváření, úpravy a mazání zařízení, pravidel upozornění, skupin, služeb a tak
dále) vyžadují ``READ_ONLY_MODE=false``; ``tests/test_standards.py`` v repozitáři
serveru vynucuje, že každý nástroj má název a výslovné příznaky read-only,
destructive, idempotent a open-world.

.. warning::

   Smazání zařízení nebo odebrání portů ze skupin asistent nevrátí. Ponechte
   ``READ_ONLY_MODE=true``, pokud uživatel nepotřebuje zapisovat, a použijte
   token LibreNMS s nejužší rolí, která stačí.
