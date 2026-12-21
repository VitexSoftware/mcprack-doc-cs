mcp-server-subreg
=================

.. image:: /_static/logos/subreg.png
   :alt: subreg logo
   :width: 96px
   :align: right

MCP server pro registrátora domén **Subreg.cz** zpřístupňující jeho SOAP API;
postavený na FastMCP a ``python3-subreg-client``. Doprovodný balíček:
``mcprack-mcp-server-subreg``. Program: ``/usr/bin/mcp-server-subreg``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-subreg

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 28 12 60

   * - Proměnná
     - Povinná
     - Význam
   * - ``SUBREG_LOCATION``
     - ano
     - Endpoint SOAP, např. ``https://soap.subreg.cz/cmd.php``
   * - ``SUBREG_URI``
     - ano
     - URI jmenného prostoru SOAP, např. ``https://soap.subreg.cz/soap``
   * - ``SUBREG_LOGIN``
     - ano
     - Přihlašovací jméno k účtu Subreg
   * - ``SUBREG_PASSWORD``
     - ano
     - Heslo k účtu Subreg (úložiště tajemství)
   * - ``SUBREG_READONLY``
     - ne
     - Ve výchozím stavu ``true``; ``false`` povolí zápisy do domén, DNS,
       kontaktů a účtování

Registrace:

.. code-block:: bash

   sudo mcprack server edit mcp-server-subreg \
       --set-env SUBREG_LOCATION=https://soap.subreg.cz/cmd.php \
       --set-env SUBREG_URI=https://soap.subreg.cz/soap \
       --set-env SUBREG_LOGIN=myaccount \
       --add-secret-key SUBREG_PASSWORD
   sudo mcprack secret set mcp-server-subreg SUBREG_PASSWORD

Nástroje
--------

- Jen čtení: ``check_domain``, ``info_domain``, ``domains_list``, ``pricelist``,
  ``get_pricelist``, ``get_credit``, ``users_list``, ``info_user``,
  ``get_dns_zone``, ``info_contact``, ``contacts_list``, ``info_order``,
  ``get_tld_info``.
- Měnící (vyžadují ``SUBREG_READONLY=false``): ``register_domain``,
  ``renew_domain``, ``delete_domain``, ``add_dns_record``, ``delete_dns_record``,
  ``create_contact``, ``update_contact``, ``credit_correction``.

.. warning::

   Registrace, prodloužení a mazání domén utrácí kredit a týká se produkčních
   jmen. Nikdy nezapínejte zápisy asistentovi, kterému byste nesvěřili účet
   u registrátora, a nové postupy nejprve vyzkoušejte na testovacím účtu.
