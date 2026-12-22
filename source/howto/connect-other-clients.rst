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

Stránka Konfigurace klienta
---------------------------

Na stránce *Konfigurace klienta* (``/client-config``) vyberete aplikaci, ve
které chcete mcprack používat. Seznam lze filtrovat psaním a doporučený klient
je označen hvězdičkou. Záložka *Automaticky* ukáže příkazy, které nainstalují
synchronizační nástroj, jenž pak udržuje vaše servery aktuální.

.. figure:: /_static/screenshots/client-config.png
   :alt: Konfigurace klienta: výběr aplikace a automatické nastavení
   :width: 100%

   Výběr aplikace a automatické nastavení

Záložka *Ručně* obsahuje hotovou konfiguraci ke zkopírování nebo stažení.

.. figure:: /_static/screenshots/client-config-manual.png
   :alt: Konfigurace klienta: ruční nastavení
   :width: 100%

   Ruční nastavení

Stažení
-------

Konfigurace klienta obsahuje jednu položku (a URL relé) na každý vybraný
server, který má uživatel zapnutý a povolený. Chcete-li více serverů pod jednou
URL, vytvořte skupinu serverů (viz níže).

Stejnou konfiguraci lze získat i z API nebo z příkazové řádky:

.. code-block:: bash

   curl -H "Authorization: Bearer $TOKEN" \
        https://mcprack.example.com/api/v1/me/config/cursor
   sudo mcprack user config download alice vscode --out mcp.json

``user config download`` vytvoří soubor s právy ``0600``.

.. warning::

  Formáty ``claude``, ``cursor``, ``copilot`` a ``vscode`` mají v URL
  podepsaný token uživatele. Soubor je přihlašovací údaj: neukládejte ho do
  repozitáře.

Skupiny serverů jako samostatné endpointy
-----------------------------------------

Malý lokální model nebo
bezobslužný agent s jediným úkolem pracuje lépe s několika servery, proto je
každá **skupina serverů** (*Servers → Groups*) agregovaným endpointem s jedinou URL:

.. code-block:: text

   /proxy/mcp/aggregate/p/<group id>            # Authorization: Bearer
   /proxy/mcp/aggregate/<token>/p/<group id>    # signed path token

Obsluhuje ty servery skupiny, které smíte používat (vypnuté a zakázané se
vynechají; není-li použitelný žádný → ``403``), a nikdy nemění vaše odběry.
Skupina vlastněná někým jiným funguje, pokud je sdílená s vámi nebo se všemi.
Administrátoři spravují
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
