mcp-server-webdriver
====================

.. image:: /_static/logos/webdriver.png
   :alt: webdriver logo
   :width: 96px
   :align: right

MCP server, který dává AI agentovi přímý přístup k prohlížeči **Firefox** přes
Selenium WebDriver: ovládání prohlížeče a k tomu informace z vývojářských nástrojů
(chyby JavaScriptu, výstup konzole, nenačtené síťové zdroje, vypočtené CSS)
zachytávané přes WebDriver BiDi. Doprovodný balíček:
``mcprack-mcp-server-webdriver``. Program: ``/usr/bin/mcp-server-webdriver``.

.. code-block:: bash

   sudo apt install mcprack-mcp-server-webdriver

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Proměnná
     - Výchozí
     - Význam
   * - ``WEBDRIVER_READONLY``
     - ``true``
     - ``false`` povolí nástroje, které mění stránku (klikání, vyplňování,
       nahrávání, výběr, ``execute_js``, stisky kláves, dialogy, cookies,
       úložiště)
   * - ``GECKODRIVER_PATH``
     - nenastaveno
     - Absolutní cesta ke ``geckodriver`` (nejvyšší priorita)
   * - ``GECKODRIVER_AUTO_INSTALL``
     - ``true``
     - ``false`` vypne záložní řešení přes webdriver-manager
   * - ``FIREFOX_BINARY``
     - nenastaveno
     - Vlastní spustitelný soubor Firefoxu
   * - ``FIREFOX_PROFILE``, ``FIREFOX_PROFILE_DIR``
     - nenastaveno
     - Pojmenovaný profil nebo adresář profilu

Nástroje
--------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Skupina
     - Nástroje
   * - Relace
     - ``browser_open``, ``browser_close``, ``browser_status``
   * - Navigace
     - ``browser_navigate``, ``browser_back``, ``browser_forward``,
       ``browser_refresh``, ``browser_screenshot``
   * - Zkoumání stránky
     - ``browser_get_title/url/source/text/attribute``, ``browser_find_elements``,
       ``browser_get_cookies``, ``browser_get_storage``
   * - Interakce (vyžaduje ``WEBDRIVER_READONLY=false``)
     - ``browser_click``, ``browser_fill``, ``browser_select``,
       ``browser_execute_js``, ``browser_press_key``, ``browser_upload_file``,
       dialogy, cookies, úložiště
   * - Vývojářské nástroje
     - ``devtools_report``, ``devtools_js_errors``, ``devtools_console``,
       ``devtools_network_failed``, ``devtools_network_all``,
       ``devtools_computed_css``, ``devtools_element_info``,
       ``devtools_css_variables``, ``devtools_performance``

.. warning::

   Prohlížeč běží na hostiteli mcpracku pod uživatelem služby. Nástroje, které
   mění stránku, a ``browser_execute_js`` jednají s cookies tohoto prohlížeče
   a z jeho místa v síti (včetně vaší vnitřní sítě). Ponechte ho jen pro čtení,
   pokud zápis nepotřebujete, a zkombinujte to s filtrem odchozího provozu
   popsaným v :doc:`../security/policies`. Firefox a ``geckodriver`` musí být na
   hostiteli nainstalovány.
