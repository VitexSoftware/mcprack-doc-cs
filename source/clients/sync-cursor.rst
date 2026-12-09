Mcprack-synchronizátor kurzoru IDE
==================================

Udržuje soubor ``mcp.json`` v IDE Cursora v synchronizaci se službou Mcprack. Vyvinutý na základě :doc:`mcprack-client`; klíč mapy serverů je ``mcpServers``.
:doc:`mcprack-client`; the key of the servers map is ``mcpServers``.

.. code-block:: bash

   sudo apt install mcprack-sync-cursor
   mcprack-sync-cursor configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token
   mcprack-sync-cursor sync
   mcprack-sync-cursor sync --dry-run
   mcprack-sync-cursor status

The target file is the first that exists of ``~/.config/Cursor/User/mcp.json`` and
``~/.cursor/mcp.json`` (Linux; the macOS and Windows equivalents are used there);
mcprack-sync-cursor configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token

mcprack-sync-cursor sync

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-cursor.timer

mcprack-sync-cursor sync --dry-run
mcprack-sync-cursor status
