mcp-server-adb
==============

.. image:: /_static/logos/adb.png
   :alt: adb logo
   :width: 96px
   :align: right

MCP server, který přes **ADB ovládá telefon s Androidem**: hovory, textové
zprávy, kontakty, aplikace, práci s obrazovkou a média. Vychází z pluginu
``phone-mcp``. Doprovodný balíček: ``mcprack-mcp-server-adb``. Program:
``/usr/bin/mcp-server-adb``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-adb

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 34 10 56

   * - Proměnná
     - Povinná
     - Význam
   * - ``(none)``
     - ne
     - Žádné proměnné; server komunikuje s prvním zařízením, které ``adb`` vidí

Registrace:

.. code-block:: bash

   sudo mcprack server show mcp-server-adb
   sudo mcprack server edit mcp-server-adb --add-secret-key <SECRET_VARIABLE>
   sudo mcprack secret set mcp-server-adb <SECRET_VARIABLE>

``<SECRET_VARIABLE>`` nahraďte postupně každou tajnou proměnnou z tabulky.

Nástroje
--------

- Hovory a zprávy: ``call_number``, ``end_call``, ``receive_incoming_call``,
  ``send_text_message``, ``receive_text_messages``, ``get_sent_messages``.
- Kontakty: ``get_contacts``, ``create_contact``.
- Aplikace a obrazovka: ``list_installed_apps``, ``launch_app_activity``,
  ``terminate_app``, ``get_current_window``, ``analyze_screen``,
  ``interact_with_screen``, ``open_url``, ``play_media``, ``set_alarm``,
  ``start_screen_recording``.

.. warning::

   Tento server nemá přepínač režimu jen pro čtení. Volání, psaní zpráv a práce
   s obrazovkou se dějí na skutečném telefonu; připojujte jen zařízení, které jste
   ochotni nechat asistenta ovládat, a ladění přes USB zapněte jen na něm.
