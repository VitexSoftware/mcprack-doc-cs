Připojování dalších klientů
===========================

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Client
     - Format name
     - Where the file goes
   * - Claude Desktop
     - ``claude``
     - Linux ``~/.config/Claude/claude_desktop_config.json``
   * - Claude Code
     - ``claude-code``
     - ``.mcp.json`` in a project, or ``claude mcp add`` (:doc:`connect-claude-code`)
   * - Cursor
     - ``cursor``
     - Linux ``~/.config/Cursor/User/mcp.json`` (or ``~/.cursor/mcp.json`` if that exists)
   * - VS Code / GitHub Copilot
     - ``vscode`` (alias ``copilot``)
     - Linux ``~/.config/Code/User/mcp.json`` (the user profile)

Download
--------

`user config download` vytvoří soubor se zásobníkem `0600`.
Udržení v souladu
Místo ruční stahování použijte nástroj pro synchronizaci: :doc:`../clients/sync-claude`, :doc:`../clients/sync-cursor`, :doc:`../clients/sync-vscode`.
Claude Desktop servery na vzdálené umístění

Pokud Claude Desktop přijímá vzdálenou položku ``~/.config/Code/User/mcp.json`` v souboru `claude_desktop_config.json`, záleží na verzi; na verzích, které nepodporují, přidejte do dialogu připojovacího nástroje aplikace server pro MCP individuálně. Pokud chcete připojit server MCP jednotlivě, otevřete jeho detailní kartu a zkopírujte povolený adresu přenosu.

.. code-block:: bash

   curl -H "Authorization: Bearer $TOKEN" \
        https://mcprack.example.com/api/v1/me/config/cursor
   curl -H "Authorization: Bearer $TOKEN" \
        'https://mcprack.example.com/api/v1/me/config/cursor?mode=servers'
   sudo mcprack user config download alice vscode --out mcp.json
   sudo mcprack user config download alice vscode --per-server --out mcp.json

``user config download`` creates the file with mode ``0600``.

.. warning::

  The ``claude``, ``cursor``, ``copilot`` and ``vscode`` formats carry a signed
  user token in the aggregate URL. The file is a credential: do not commit it.

Skupiny serverů jako samostatné endpointy
-----------------------------------------

Agregát nabízí všechny servery, které jste si předplatili. Malý lokální model
nebo agent bez dozoru s jedním úkolem funguje lépe s několika servery, proto je
každá **skupina serverů** (*Servery → Skupiny*) také samostatným agregačním
endpointem:

.. code-block:: text

   /proxy/mcp/aggregate/p/<id skupiny>            # Authorization: Bearer
   /proxy/mcp/aggregate/<token>/p/<id skupiny>    # podepsaný token v cestě

Nabízí servery skupiny, které smíte používat (vypnuté nebo zakázané vynechá;
žádný použitelný → ``403``) a nikdy nemění vaše předplatné. Cizí skupina funguje,
je-li sdílená s vámi nebo se všemi. Názvy nástrojů jsou stejné jako v plném
agregátu. Administrátoři spravují skupiny libovolného uživatele příkazem
``mcprack user preset list|set|delete``.

Úlohy MultiFlexi
----------------

Aplikace MultiFlexi **MCPRack LLM Agent** používá agregovanou adresu bez
konfiguračního souboru. Postup popisuje :doc:`connect-multiflexi-llm`.

Keep it in sync
---------------

Instead of downloading by hand, run a sync tool: :doc:`../clients/sync-claude`,
:doc:`../clients/sync-cursor`, :doc:`../clients/sync-vscode`.

Claude Desktop remote servers
-----------------------------

Whether Claude Desktop accepts a remote ``url`` entry in
``claude_desktop_config.json`` depends on its version; on versions that do not,
add the aggregate server in the application's connector dialog. To connect an
individual MCP server instead, open its detail card and copy its permitted relay
URL.
