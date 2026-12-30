Co je mcprack?
==============

Problém
-------

Zpřístupnit AI klientovi MCP server obvykle znamená nainstalovat server na každou
pracovní stanici, zapsat jeho přihlašovací údaje do JSON souboru a obojí udržovat
aktuální. To se špatně škáluje a tajemství unikají do souborů, které se kopírují,
commitují a zálohují.

Jak to mcprack řeší
-------------------

.. code-block:: text

   AI client (Claude, Cursor, VS Code ...)
           │   HTTPS, one URL per server
           ▼
   mcprack  /proxy/mcp/...        ← identifies the user, checks permissions
           │
           ├─ server has a command → per-user fastmcp process (loopback)
           └─ server has a URL     → relay to that backend
                                     (credentials injected on the server)

1. Administrátor **zaregistruje** MCP servery (lokální příkaz nebo síťovou URL)
   a jednou uloží jejich přihlašovací údaje.
2. Uživatel si **vybere** servery, které smí používat, a vygenerovanou
   konfiguraci si **stáhne nebo synchronizuje**.
3. Klient posílá každý požadavek na mcprack, který ověří volajícího, spustí nebo
   osloví backend a požadavek předá.

Kdo co používá
--------------

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Role
     - Typické úkoly
   * - Administrátor
     - Registruje servery, ukládá přihlašovací údaje, uděluje přístup, používá
       šablony, čte auditní záznam, spouští příkazy CLI ``mcprack``
   * - Uživatel
     - Vybírá servery, nastavuje vlastní přihlašovací údaje, vytváří API tokeny,
       stahuje nebo synchronizuje konfiguraci klienta
   * - Provozovatel
     - Instaluje balíček, nastavuje ``/etc/mcprack/env``, předřazuje reverzní
       proxy, dohlíží na službu

Práce z terminálu
-----------------

:doc:`mcprack-tui <clients/mcprack-tui>` je aplikace ovládaná klávesnicí, která
spravuje místní i vzdálenou instanci přes :doc:`REST API <reference/rest-api>`.
Můžete v ní:

- **používat instanci**: procházet katalog, odebírat servery, žádat o přístup,
  konfigurovat servery a soukromé instance, spravovat dovednosti agentů a API
  tokeny a uložit konfiguraci klienta;
- **spravovat ji**: servery, uživatele a oprávnění, žádosti o přístup, šablony,
  LLM modely, backendy a spotřebu a auditní záznam;
- **chatovat s modely** v několika oknech, s dovednostmi agentů a s MCP nástroji
  skupiny serverů nebo serverů běžících na vašem počítači, přičemž každé volání
  nástroje schvalujete;
- **porovnávat modely a agenty**: jeden prompt do mnoha oken, test modelů,
  hodnocení a export;
- **spouštět AI agenty**, třeba Claude Code, Codex nebo Cline, v oknech
  terminálu s konfigurací z nainstalovaných synchronizačních nástrojů.

Čím mcprack není
----------------

- Neimplementuje MCP servery; hostuje je a zprostředkovává přístup k nim. Servery,
  které mají *doprovodný balíček* pro mcprack, se zaregistrují samy — viz
  :doc:`servers/index`.
- Není poskytovatelem identity. Ověřuje proti lokálním účtům nebo LDAP / Active
  Directory a tokeny OAuth vydává jen pro MCP klienty.
