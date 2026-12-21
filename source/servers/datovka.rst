mcp-server-datovka
==================

.. image:: /_static/logos/datovka.png
   :alt: datovka logo
   :width: 96px
   :align: right

MCP server pro český systém datových schránek **ISDS** postavený na FastMCP a
``python3-datovka``. Doprovodný balíček: ``mcprack-mcp-server-datovka``. Program:
``/usr/bin/mcp-server-datovka``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-datovka

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 25 25 50

   * - Proměnná
     - Výchozí hodnota
     - Význam
   * - ``DATOVKA_USERNAME``
     - *povinná*
     - Přihlašovací jméno do ISDS
   * - ``DATOVKA_PASSWORD``
     - *povinná*
     - Heslo do ISDS (uložte do úložiště tajemství)
   * - ``DATOVKA_URL``
     - produkční endpoint
     - Při zkoušení použijte testovací prostředí (``https://ws1.czebox.cz/``)
   * - ``DATOVKA_SAVE_DIR``
     - ``~/datovka-attachments``
     - Kam ``save_attachments`` zapisuje soubory
   * - ``READ_ONLY``
     - ``true``
     - Dokud je true, ``send_message``, ``send_text_message`` a
       ``mark_message_read`` se odmítají

Běžné hodnoty uveďte v registraci a heslo ponechte v úložišti tajemství:

.. code-block:: bash

   sudo mcprack server edit mcp-server-datovka \
       --set-env DATOVKA_URL=https://ws1.czebox.cz/ \
       --add-secret-key DATOVKA_USERNAME --add-secret-key DATOVKA_PASSWORD \
       --allow-user-override
   sudo mcprack secret set mcp-server-datovka DATOVKA_USERNAME
   sudo mcprack secret set mcp-server-datovka DATOVKA_PASSWORD

Datovými schránkami chodí právně závazné zprávy. Odesílání povolte jen lidem
oprávněným posílat za danou schránku, ideálně přes přepsání ``DATOVKA_USERNAME``
a ``DATOVKA_PASSWORD`` po uživatelích.

Nástroje
--------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Nástroj
     - Účel
   * - ``list_received_messages``, ``list_sent_messages``
     - Přehledy od nejnovějších (bez zadaného období vrací ISDS asi 90 dní)
   * - ``get_message``, ``get_sent_message``
     - Celá zpráva; obsah příloh jen na vyžádání (base64)
   * - ``save_attachments``
     - Uloží dokumenty jako soubory do ``DATOVKA_SAVE_DIR`` (nikdy nepřepisuje),
       takže velké soubory neprocházejí konverzací
   * - ``find_data_box``
     - Najde id schránky příjemce podle jména, obchodní firmy nebo IČO (nejprve
       v offline adresáři)
   * - ``send_message``, ``send_text_message``
     - Odeslání zprávy / z prostého textu sestaví PDF a odešle ho (**zápis**)
   * - ``mark_message_read``
     - Označí zprávu jako přečtenou (**zápis**)
   * - ``ping``
     - Ověří, že relace žije
