mcprack-sync-vscode
===================

.. image:: /_static/logos/vscode.png
   :alt: vscode logo
   :width: 96px
   :align: right

Udržuje soubor ``mcp.json`` pro **VS Code / GitHub Copilot** v souladu
s mcprack. Postaveno na :doc:`mcprack-client`. VS Code pojmenovává mapu serverů
``servers`` (ne ``mcpServers``) a nástroj si od mcpracku vyžádá formát
``vscode``.

.. code-block:: bash

   sudo apt install mcprack-sync-vscode
   mcprack-sync-vscode configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token
   mcprack-sync-vscode sync
   mcprack-sync-vscode status

Cílem je první existující ze souborů ``~/.config/Code/User/mcp.json`` a jeho
obdoby pro ``Code - Insiders`` (Linux), jinak uživatelská cesta stabilní verze
VS Code. Jiný cíl zadáte volbou ``--config CESTA``.

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-vscode.timer

Soubor s nastavením, ověřování dat ze serveru a návratové kódy popisuje
:doc:`mcprack-client`.

Skupiny serverů
---------------

Do klienta se registrují jen skupiny serverů, které si vyberete, vždy jedna
položka ``mcprack-<skupina>`` za skupinu. Skupiny založíte na
``<mcprack>/groups``. Vyžaduje to ``mcprack-client`` 1.8.0 nebo novější
a aktuální mcprack.

.. code-block:: bash

   mcprack-sync-vscode sync                 # zeptá se na skupiny a nechá si je potvrdit
   mcprack-sync-vscode sync --group NAZEV   # bez dotazů; lze opakovat

Volba se pamatuje. Bezobslužné spuštění použije jen ji a samo žádnou skupinu
nepřidá; bez potvrzené volby nezmění nic. Po synchronizaci v terminálu vám
nástroj nabídne hodinový uživatelský časovač systemd.

Windows
-------

Na Windows viz oddíl *Windows* v :doc:`mcprack-client`.
Konfigurace: ``%APPDATA%\Code\User\mcp.json``
