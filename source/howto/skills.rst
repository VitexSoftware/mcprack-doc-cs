Agent Skills
============

Kromě MCP serverů a doporučeného LLM umí mcprack rozdávat i **Agent Skills** -
adresáře se souborem ``SKILL.md``, které agenta učí, jak udělat určitý úkol.
Nástroje ``mcprack-sync-*`` zapisují vybrané skills do nativního adresáře skills
vašeho agenta.

Správce: nabídnutí skills
-------------------------

mcprack čte skills z ``SKILLS_DIR`` (výchozí ``/usr/share/agent-skills``, plní ho
balíček ``agent-skills``). Nic se nenabízí, dokud to správce nepovolí v
**Administrace -> Agent Skills**. Webový chat nabízí také jen povolené skills.

Pro Ansible viz proměnné ``mcprack_skills_dir`` a
``mcprack_agent_skills_install`` role ``vitexsoftware.mcprack.app``.

Uživatel: výběr a synchronizace
-------------------------------

Na stránce **Skills** zaškrtněte, které chcete, a synchronizujte jako obvykle:

.. code-block:: console

   $ mcprack-sync-claude --claude-code sync

.. list-table::
   :header-rows: 1

   * - Nástroj
     - Adresář skills
   * - ``mcprack-sync-claude --claude-code``
     - ``~/.claude/skills``
   * - ``mcprack-sync-cline``
     - ``~/.cline/skills`` (``$CLINE_DIR/skills``)
   * - ``mcprack-sync-codex``
     - ``~/.agents/skills``
   * - ``mcprack-sync-cursor``
     - ``~/.cursor/skills``
   * - ``mcprack-sync-hermes``
     - ``~/.hermes/skills`` (``$HERMES_HOME/skills``)
   * - ``mcprack-sync-omp``
     - ``~/.omp/agent/skills`` (podle profilu)
   * - ``mcprack-sync-vibe``
     - ``~/.vibe/skills`` (``$VIBE_HOME/skills``)
   * - ``mcprack-sync-vscode``
     - ``~/.copilot/skills``

Claude Desktop přijímá skills jen přes své rozhraní, bez ``--claude-code`` se
tedy žádné nezapisují.

``sync --dry-run`` ukáže, co by se změnilo, ``sync --no-skills`` skills přeskočí a
``--skills-dir CESTA`` zapíše jinam. Adresář skillu, který jste si vytvořili
sami, se ohlásí jako ``conflict (kept local)`` a zůstane netknutý; aktualizují
a mažou se jen skills, které tam zapsal mcprack.

Skripty
-------

Skript ve skillu je program, který může váš agent na vašem počítači spustit,
proto se ve výchozím stavu synchronizují jen textové soubory. Totéž platí pro
``SKILL.md``, který deklaruje hooks nebo povolené nástroje či vkládá výstup
příkazů. Povolení skriptů na daném stroji:

.. code-block:: console

   $ mcprack-sync-claude configure --url https://mcprack.example.com --allow-skill-scripts

``configure`` přepisuje celý soubor s nastavením, zadejte proto stejné volby jako
poprvé. Zapínejte to jen u mcprack, jehož správci věříte natolik, že smí na vašem
počítači spouštět programy.

Kontroly na straně klienta
--------------------------

Klient ověřuje cesty, velikosti a kontrolní součty všech souborů. Pokud cokoliv
nesedí, nezapíše se žádný skill a synchronizace skončí kódem 3. mcprack starší
než 1.13 skills nenabízí; zbytek synchronizace funguje jako dřív.
