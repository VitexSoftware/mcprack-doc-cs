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

Čím mcprack není
----------------

- Neimplementuje MCP servery; hostuje je a zprostředkovává přístup k nim. Servery,
  které mají *doprovodný balíček* pro mcprack, se zaregistrují samy — viz
  :doc:`servers/index`.
- Není poskytovatelem identity. Ověřuje proti lokálním účtům nebo LDAP / Active
  Directory a tokeny OAuth vydává jen pro MCP klienty.
