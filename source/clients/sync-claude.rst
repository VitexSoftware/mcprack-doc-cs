mcprack-sync-claude
===================

.. image:: /_static/logos/claude.png
   :alt: claude logo
   :width: 96px
   :align: right

Udržuje konfiguraci MCP pro **Claude Desktop** — a volitelně i **Claude Code** —
v souladu s katalogem mcprack. Postaveno na :doc:`mcprack-client`.

Skupiny serverů
---------------

Do klienta se registrují jen skupiny serverů, které si vyberete, vždy jedna
položka ``mcprack-<skupina>`` za skupinu. Skupiny založíte na
``<mcprack>/groups``. Vyžaduje to ``mcprack-client`` 1.8.0 nebo novější
a aktuální mcprack.

.. code-block:: bash

   mcprack-sync-claude sync                 # zeptá se na skupiny a nechá si je potvrdit
   mcprack-sync-claude sync --group NAZEV   # bez dotazů; lze opakovat

Volba se pamatuje. Bezobslužné spuštění použije jen ji a samo žádnou skupinu
nepřidá; bez potvrzené volby nezmění nic. Po synchronizaci v terminálu vám
nástroj nabídne hodinový uživatelský časovač systemd.

Instalace a nastavení
---------------------

.. code-block:: bash

   sudo apt install mcprack-sync-claude
   mcprack-sync-claude configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token

Synchronizace
-------------

.. code-block:: bash

   mcprack-sync-claude sync                 # Claude Desktop
   mcprack-sync-claude sync --dry-run       # ukáže, co by se změnilo
   mcprack-sync-claude sync --claude-code   # místo toho sloučí do ~/.claude.json
   mcprack-sync-claude status

Výchozí cíl na Linuxu je ``~/.config/Claude/claude_desktop_config.json``. Mění se
jen klíč ``mcpServers``; ostatní klíče a servery, které jste přidali sami,
zůstanou. Jména spravovaných serverů se ukládají do
``~/.local/state/mcprack-sync/<tool>.managed.json``.

.. note::

   ``--claude-code`` zapisuje do ``~/.claude.json``, tedy do souboru, který
   Claude Code sám přepisuje. Nástroj souběžné uložení pozná a sloučení zopakuje,
   pro projekt je ale obvykle čistší soubor ``.mcp.json`` bez tajemství popsaný
   v :doc:`../howto/connect-claude-code`.

Automatické aktualizace
-----------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-claude.timer

Časovač se spustí dvě minuty po startu systému a pak každou hodinu.

Windows
-------

Na Windows viz oddíl *Windows* v :doc:`mcprack-client`.
Konfigurace: ``%APPDATA%\Claude\claude_desktop_config.json``, ``%LOCALAPPDATA%\Packages\Claude_*\LocalCache\Roaming\Claude\claude_desktop_config.json``, ``%USERPROFILE%\.claude.json``
