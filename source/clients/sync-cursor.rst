mcprack-sync-cursor
===================

.. image:: /_static/logos/cursor.png
   :alt: cursor logo
   :width: 96px
   :align: right

Udržuje soubor ``mcp.json`` editoru **Cursor** v souladu s mcprack. Postaveno na
:doc:`mcprack-client`; klíč mapy serverů je ``mcpServers``.

.. code-block:: bash

   sudo apt install mcprack-sync-cursor
   mcprack-sync-cursor configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token
   mcprack-sync-cursor sync
   mcprack-sync-cursor sync --dry-run
   mcprack-sync-cursor status

Cílem je první existující ze souborů ``~/.config/Cursor/User/mcp.json`` a
``~/.cursor/mcp.json`` (Linux; na macOS a Windows se použijí odpovídající cesty);
pokud neexistuje žádný, vytvoří se první z nich. Jiný cíl zadáte volbou
``--config CESTA``.

Automatické aktualizace:

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-cursor.timer

Soubor s nastavením je společný s ostatními synchronizačními nástroji. Příkazy
``configure``, ``sync`` a ``status`` i bezpečnostní pravidla popisuje
:doc:`mcprack-client`.
