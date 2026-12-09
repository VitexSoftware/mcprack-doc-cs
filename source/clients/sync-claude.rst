Synchronizace konfigurace **Claude Desktop** — a opčinálně **Claude Code** —
============================================================================

z mcprack katalogu, postavená na :doc:`mcprack-client`.
Instalace a nastavení

Install and set up
------------------

.. code-block:: bash

   sudo apt install mcprack-sync-claude
   mcprack-sync-claude configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token

sudo apt install mcprack-sync-claude
------------------------------------

.. code-block:: bash

   mcprack-sync-claude sync                 # Claude Desktop
   mcprack-sync-claude sync --dry-run       # show what would change
   mcprack-sync-claude sync --claude-code   # merge into ~/.claude.json instead
   mcprack-sync-claude status

Default target on Linux: ``~/.config/Claude/claude_desktop_config.json``. Only the
``mcpServers`` key is updated; other keys and servers you added yourself are kept.
The managed server names are remembered in
``~/.local/state/mcprack-sync/<tool>.managed.json``.

.. note::

   ``--claude-code`` writes into ``~/.claude.json``, a file Claude Code itself
   rewrites. The tool detects a concurrent save and merges again, but for a
   project it is usually cleaner to use the secret-free ``.mcp.json`` described in
   :doc:`../howto/connect-claude-code`.

Výchozí cíl na Linuxu: ``~/.config/Claude/claude_desktop_config.json``. Aktualizována je pouze klíč `mcpServers`; ostatní klíče a servery, které jste přidali sami, zůstanou neproměněné. Jména spravovaných serverů jsou uložena v ``mcpServers``.
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-claude.timer

Automatické aktualizace
