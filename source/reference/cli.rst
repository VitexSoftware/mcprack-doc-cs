Referenční příručka příkazového řádku
=====================================

``mcprack`` načte ``/etc/mcprack/env``, pokud ho smí číst, proto ho spouštějte se
``sudo`` (nebo jako člen skupiny ``mcprack``). ``mcprack COMMAND --help`` ukáže
volby libovolného příkazu.

Servery
-------

.. list-table::
   :widths: 34 66

   * - ``server list`` / ``show NAME``
     - Vypsat servery / zobrazit netajnou konfiguraci jednoho
   * - ``server create NAME``
     - Vytvořit server, nebo ho na místě upravit (idempotentní). Volby:
       ``--label``, ``--transport stdio|http|sse``, ``--command``, ``--arg``
       (opakovatelná), ``--url``, ``--category``, ``--enabled/--disabled``,
       ``--set-env KEY=VALUE``
   * - ``server edit NAME``
     - Změnit popisek, popis, kategorii, příkaz, argumenty, URL, ověřovací
       hlavičku, prostředí (``--set-env``, ``--unset-env``),
       ``--add-secret-key``, ``--allow-user-override``
   * - ``server enable`` / ``disable NAME``
     - Zobrazit nebo skrýt server
   * - ``server delete NAME``
     - Smazat server a jeho uložená tajemství
   * - ``server import-env NAME FILE``
     - Importovat dvojice ``KEY=VALUE`` ze souboru ``.env``; klíče vypadající
       jako přihlašovací údaje jdou do úložiště tajemství
   * - ``server test NAME``
     - Připojit se, provést MCP handshake a vypsat nástroje, zdroje a prompty
       (``--timeout``, ``--json``)
   * - ``server probe COMMAND``
     - Totéž pro neregistrovaný příkaz (``--set-env``)

Tajemství
---------

.. list-table::
   :widths: 34 66

   * - ``secret backend``
     - Které úložiště je aktivní
   * - ``secret list SERVER``
     - Které deklarované klíče mají hodnotu
   * - ``secret set SERVER KEY``
     - Nastavit hodnotu (``--value`` nebo skrytý dotaz)
   * - ``secret unset SERVER KEY``
     - Odstranit hodnotu

Uživatelé
---------

.. list-table::
   :widths: 34 66

   * - ``user list``, ``create``, ``delete``
     - Správa lokálních účtů
       (``create --username --password --email --admin``)
   * - ``user promote`` / ``demote``
     - Udělit nebo odebrat příznak administrátora
   * - ``user enable`` / ``disable``
     - Povolit nebo zablokovat přihlášení (zablokování zastaví i jeho MCP
       procesy)
   * - ``user passwd``
     - Nastavit nové lokální heslo
   * - ``user starter-group USER`` / ``--all``
     - Přidat stávajícím účtům skupinu **MCPRack** se serverem
       ``mcprack-management`` (nové účty ji dostanou samy; výslovný zákaz
       zůstává)
   * - ``user revoke-tokens USER``
     - Zneplatnit proxy URL, API tokeny a tokeny OAuth; zastavit procesy
   * - ``user mfa-status USER`` / ``mfa-reset USER``
     - Stav dvoufaktorového ověření; vypnout ho a ukončit relace
   * - ``user server allow|deny USER SERVER``
     - Oprávnění k jednomu serveru
   * - ``user server list USER`` / ``select USER SERVER...``
     - Zobrazit stav / nastavit servery ve vygenerované konfiguraci
   * - ``user override list|set|reset``
     - Vlastní přihlašovací údaje (:doc:`../concepts/access-control`)
   * - ``user token create USER --name N``
     - Osobní API token (``--scope`` opakovatelná, ``--expires-in-days`` nebo
       ``--no-expiry``, ``--output FILE`` ho zapíše s právy ``0600``; hodnota se
       zobrazí jen jednou). ``user token list USER [--all]``,
       ``user token revoke USER ID``
   * - ``user preset list|set|delete``
     - Skupiny serverů uživatele:
       ``user preset set USER NAME --server S...``; ``list`` ukáže agregovanou
       URL každé skupiny
   * - ``user config show|download|verify USER [CLIENT]``
     - Vypsat, uložit (práva ``0600``) nebo ověřit vygenerovanou konfiguraci.
       ``show`` a ``download`` přijímají ``--per-server`` pro jednu URL na každý
       vybraný server místo agregátu (:doc:`../howto/verify-config`,
       :doc:`client-formats`)

LLM brána
---------

``llm model add|set|list|grant``, ``llm seed``, ``llm usage``, ``llm calibrate``,
``llm price-calc`` a ``llm sync`` (sladí modely s ``/models`` poskytovatele;
``--quiet``) — viz :doc:`../howto/llm-gateway`.

Šablony
-------

``template list``, ``show``, ``create NAME --label``, ``delete``,
``set-servers NAME --allow/--deny/--select/--deselect SERVER``,
``apply NAME USER``.

Údržba
------

.. list-table::
   :widths: 34 66

   * - ``create-admin``
     - Vytvořit prvního lokálního administrátora (``--username``,
       ``--password-file`` nebo dotaz)
   * - ``init-config``
     - Vytvořit nebo opravit ``/etc/mcprack/env`` (vygeneruje ``SECRET_KEY``)
   * - ``db upgrade`` / ``downgrade`` / ``current`` / ``history``
     - Databázové migrace
   * - ``audit-archive``
     - Export a smazání starých auditních záznamů (``--days``,
       ``--format json|csv``, ``--output``, ``--dry-run``)
   * - ``audit-verify``
     - Porovnání tabulky auditu s jejím podepsaným zrcadlem
       (:doc:`../security/audit-mirror`)

Samostatný nástroj
------------------

``mcprack-mcp-probe [--tools] [--call NAME --args JSON] [--method M] [--bearer] URL``
otestuje libovolný HTTP endpoint MCP (:doc:`../howto/verify-config`).
