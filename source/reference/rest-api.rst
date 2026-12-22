REST API
========

API je pod ``/api/v1``. Strojově čitelný popis najdete na
``/api/v1/openapi.json`` (OpenAPI 3).
Hotovým terminálovým klientem tohoto API je :doc:`../clients/mcprack-tui`.

Ověřování
---------

- **Bearer token** — osobní API token: ``Authorization: Bearer mcr_...``. Co smí,
  omezují jeho scopes (:doc:`../concepts/relay-and-tokens`).
- **Cookie relace** — relace prohlížeče. Požadavky měnící stav pak potřebují CSRF
  token v hlavičce ``X-CSRFToken``. Správci přihlášení přes cookie potřebují
  dvoufaktorové ověření a u nebezpečných akcí čerstvé potvrzení
  (``POST /auth/reauth``, :doc:`../security/reauthentication`).

Odpovědi jsou v JSON: ``{"data": ...}`` (u seznamů s ``pagination``) nebo
``{"error": {"code": ..., "message": ...}}``. Běžné kódy: ``unauthorized`` (401),
``forbidden`` a ``insufficient_scope`` (403), ``reauth_required`` a
``mfa_required`` (403), ``invalid_request`` (400), ``conflict`` (409).

Endpointy pro uživatele
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 12 38 50

   * - Metoda
     - Cesta
     - Účel
   * - GET
     - ``/me``
     - Profil přihlášeného uživatele
   * - GET, POST
     - ``/tokens``
     - Vypsat / vytvořit API tokeny (hodnota se zobrazí jen jednou; scopes a platnost v těle)
   * - DELETE
     - ``/tokens/{tokenId}``
     - Zneplatnit token
   * - GET
     - ``/servers``
     - Servery viditelné uživateli
   * - GET
     - ``/me/catalog``
     - Všechny položky katalogu se stavem oprávnění, výběru, přepsání a žádosti o přístup
   * - GET
     - ``/servers/{serverId}/configuration-schema``
     - Povolené konfigurační klíče uživatele s typem, výchozí hodnotou, volbami a příznaky povinný/tajný; které povinné klíče ještě chybí
   * - GET, PUT
     - ``/me/selections``
     - Vybrané servery
   * - POST, DELETE
     - ``/me/selections/{serverId}``
     - Idempotentně přidat / odebrat jeden povolený server
   * - GET
     - ``/me/access-requests``
     - Žádosti uživatele o přístup
   * - POST
     - ``/me/access-requests/{serverId}``
     - Požádat o přístup k zakázanému serveru
   * - GET, PUT, DELETE
     - ``/me/overrides/{serverId}``
     - Osobní přepsání přihlašovacích údajů (``?reveal=1`` vrací hodnoty)
   * - GET
     - ``/me/instances``
     - Vaše soukromé instance serverů (``?parent_id=``)
   * - POST
     - ``/me/servers/{serverId}/instances``
     - Vytvoření instance
   * - PATCH, DELETE
     - ``/me/instances/{serverId}``
     - Přejmenování / smazání instance
   * - PUT, DELETE
     - ``/me/servers/{serverId}/icon``
     - Nastavení / odstranění vlastní ikony (JSON ``mimetype``, ``data_base64``)
   * - GET
     - ``/me/config/{client}``
     - Vygenerovaná konfigurace: ``claude``, ``claude-code``, ``cursor``, ``vscode``,
       ``copilot``. ``?auth=token|oauth`` volí podobu hlavičky pro ``claude-code``
   * - POST
     - ``/auth/reauth``
     - Potvrdit heslo (a kód) pro správcovské akce

Endpointy pro správce
---------------------

.. list-table::
   :header-rows: 1
   :widths: 12 46 42

   * - Metoda
     - Cesta
     - Účel
   * - GET, POST
     - ``/admin/servers``
     - Vypsat (``?include_health=1``) / registrovat servery
   * - GET, PUT, DELETE
     - ``/admin/servers/{serverId}``
     - Jeden server (``?reveal_secrets=1`` vrací jeho tajemství — auditováno)
   * - GET
     - ``/admin/instances``
     - Instance všech uživatelů (``?user_id=``)
   * - DELETE
     - ``/admin/instances/{serverId}``
     - Smazání instance
   * - GET, POST
     - ``/admin/users``
     - Vypsat / vytvořit uživatele
   * - GET, PUT, DELETE
     - ``/admin/users/{userId}``
     - Jeden uživatel a jeho oprávnění
   * - GET, PUT
     - ``/admin/users/{userId}/selections``
     - Výběr uživatele
   * - GET, PUT, DELETE
     - ``/admin/users/{userId}/overrides/{serverId}``
     - Přepsání uživatele
   * - GET
     - ``/admin/users/{userId}/config/{client}``
     - Vygenerovaná konfigurace uživatele
   * - POST
     - ``/admin/users/{userId}/mfa-reset``
     - Vypnout dvoufaktorové ověření
   * - POST
     - ``/admin/users/{userId}/revoke-tokens``
     - Zneplatnit všechny programové přístupové údaje
   * - POST
     - ``/admin/users/{userId}/apply-template``
     - Použít šablonu
   * - GET, POST
     - ``/admin/templates``
     - Vypsat / vytvořit šablony
   * - GET, PUT, DELETE
     - ``/admin/templates/{templateId}``
     - Jedna šablona
   * - GET
     - ``/admin/access-requests``
     - Čekající žádosti (nebo filtr ``?status=approved|denied|all``)
   * - POST
     - ``/admin/access-requests/{userId}/{serverId}/{decision}``
     - Schválit (``approve``) nebo zamítnout (``deny``) žádost o přístup
   * - GET
     - ``/audit-log``
     - Auditní záznam (lze filtrovat)

Token potřebuje ``admin:read`` pro GET a ``admin:write`` pro vše ostatní.

Správcovský MCP endpoint
------------------------

``/mcp/management`` je MCP endpoint chráněný OAuth/Bearer, oddělený od
``/proxy/mcp``. Zpřístupňuje výše uvedené operace jako anotované nástroje pro
agenty. Cookie relace prohlížeče nepřijímá. Nástroje se filtrují podle role účtu a
scopes tokenu a jejich změny procházejí týmiž REST obsluhami, které jsou uvedeny
zde. Viz :doc:`../howto/manage-with-ai-agent`.

Příklad
-------

.. code-block:: bash

   TOKEN=mcr_...
   curl -s -H "Authorization: Bearer $TOKEN" https://mcprack.example.com/api/v1/servers
   curl -s -X POST -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
        -d '{"name": "ci", "scopes": ["proxy:access"], "expires_in_days": 30}' \
        https://mcprack.example.com/api/v1/tokens
