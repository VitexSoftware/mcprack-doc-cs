Připojení dalších klientů
=========================

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Klient
     - Název formátu
     - Kam soubor patří
   * - Claude Desktop
     - ``claude``
     - Linux ``~/.config/Claude/claude_desktop_config.json``
   * - Claude Code
     - ``claude-code``
     - ``.mcp.json`` v projektu, nebo ``claude mcp add``
       (:doc:`connect-claude-code`)
   * - Cursor
     - ``cursor``
     - Linux ``~/.config/Cursor/User/mcp.json`` (nebo ``~/.cursor/mcp.json``,
       pokud existuje)
   * - VS Code / GitHub Copilot
     - ``vscode`` (alias ``copilot``)
     - Linux ``~/.config/Code/User/mcp.json`` (uživatelský profil)

Stažení
-------

Konfigurace klienta má ve výchozím stavu jedinou položku ``mcprack``, jejíž URL
je agregovaný endpoint uživatele. Zpřístupňuje jen servery, které má daný
uživatel zapnuté, povolené a vybrané. Chcete-li místo toho jednu položku (a URL
relé) na každý vybraný server, použijte ``?mode=servers`` nebo ``--per-server``.

V katalogu použijte *Download Config* nebo *Konfigurace klienta*, případně:

.. code-block:: bash

   curl -H "Authorization: Bearer $TOKEN" \
        https://mcprack.example.com/api/v1/me/config/cursor
   curl -H "Authorization: Bearer $TOKEN" \
        'https://mcprack.example.com/api/v1/me/config/cursor?mode=servers'
   sudo mcprack user config download alice vscode --out mcp.json
   sudo mcprack user config download alice vscode --per-server --out mcp.json

``user config download`` vytvoří soubor s právy ``0600``.

.. warning::

  Formáty ``claude``, ``cursor``, ``copilot`` a ``vscode`` mají v agregované URL
  podepsaný token uživatele. Soubor je přihlašovací údaj: neukládejte ho do
  repozitáře.

Skupiny serverů jako samostatné endpointy
-----------------------------------------

Agregát zpřístupňuje všechny servery, které odebíráte. Malý lokální model nebo
bezobslužný agent s jediným úkolem pracuje lépe s několika servery, proto je i
každá **skupina serverů** (*Servers → Groups*) agregovaným endpointem:

.. code-block:: text

   /proxy/mcp/aggregate/p/<group id>            # Authorization: Bearer
   /proxy/mcp/aggregate/<token>/p/<group id>    # signed path token

Obsluhuje ty servery skupiny, které smíte používat (vypnuté a zakázané se
vynechají; není-li použitelný žádný → ``403``), a nikdy nemění vaše odběry.
Skupina vlastněná někým jiným funguje, pokud je sdílená s vámi nebo se všemi.
Názvy nástrojů jsou stejné jako v úplném agregátu. Administrátoři spravují
skupiny libovolného uživatele příkazem ``mcprack user preset list|set|delete``.

Úlohy MultiFlexi
----------------

Aplikace MultiFlexi **MCPRack LLM Agent** používá agregovanou URL bez
konfiguračního souboru. Viz :doc:`connect-multiflexi-llm`.

Udržování v synchronizaci
-------------------------

Místo ručního stahování spouštějte synchronizační nástroj:
:doc:`../clients/sync-claude`, :doc:`../clients/sync-cursor`,
:doc:`../clients/sync-vscode`.

Vzdálené servery v Claude Desktop
---------------------------------

Zda Claude Desktop přijme v ``claude_desktop_config.json`` položku se vzdálenou
``url``, závisí na jeho verzi; u verzí, které ji nepřijímají, přidejte agregovaný
server v dialogu konektorů aplikace. Chcete-li místo toho připojit jednotlivý MCP
server, otevřete jeho kartu a zkopírujte povolenou URL relé.
