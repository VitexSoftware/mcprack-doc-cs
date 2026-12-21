mcp-server-email
================

.. image:: /_static/logos/email.png
   :alt: email logo
   :width: 96px
   :align: right

MCP server pro **čtení, vyhledávání, třídění a odesílání e-mailů** přes IMAP a
SMTP (původní projekt: ``Wh1isper/mcp-email-server``). Doprovodný balíček:
``mcprack-mcp-server-email``. Program: ``/usr/bin/mcp-server-email``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-email

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``MCP_EMAIL_SERVER_EMAIL_ADDRESS``
     - ano
     - Adresa poštovní schránky
   * - ``MCP_EMAIL_SERVER_PASSWORD``
     - ano
     - Heslo nebo heslo aplikace (úložiště tajemství)
   * - ``MCP_EMAIL_SERVER_IMAP_HOST``
     - ano
     - Server IMAP
   * - ``MCP_EMAIL_SERVER_IMAP_PORT``
     - ne
     - Port IMAP
   * - ``MCP_EMAIL_SERVER_SMTP_HOST``
     - ne
     - Server SMTP
   * - ``MCP_EMAIL_SERVER_SMTP_PORT``
     - ne
     - Port SMTP
   * - ``MCP_EMAIL_SERVER_IMAP_SSL / _SMTP_SSL``
     - ne
     - Použít implicitní TLS
   * - ``MCP_EMAIL_SERVER_USER_NAME, _FULL_NAME``
     - ne
     - Přihlašovací a zobrazované jméno
   * - ``MCP_EMAIL_SERVER_IMAP_PASSWORD, _SMTP_PASSWORD``
     - ne
     - Oddělená hesla pro IMAP a SMTP (úložiště tajemství)

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-email
   sudo mcprack server edit mcp-server-email --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-email <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Režim jen pro čtení: úplný seznam proměnných a volby pro čtení najdete v README
původního projektu a v ``/usr/share/mcp-server-email/server.json``.

Nástroje
--------

- Výpis, čtení, vyhledávání a třídění zpráv a odesílání pošty. Balíček obsahuje
  vlastní ``server.json`` se všemi proměnnými.

.. warning::

   Odeslanou poštu nelze vzít zpět. Použijte raději schránku určenou pro
   asistenta, ne svou osobní.
