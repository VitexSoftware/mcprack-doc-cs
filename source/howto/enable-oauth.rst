Zapnutí MCP OAuth
=================

S OAuth se MCP klienti, například Claude, přihlašují sami a místo tajemství v URL
drží odvolatelné Bearer tokeny.

.. code-block:: bash

   # /etc/mcprack/env
   OAUTH_ENABLED=true
   PUBLIC_BASE_URL=https://mcprack.example.com

mcprack pak poskytuje objevovací dokumenty
(``/.well-known/oauth-protected-resource``,
``/.well-known/oauth-authorization-server``) a endpointy ``/oauth/authorize``,
``/oauth/token``, ``/oauth/register`` a ``/oauth/revoke``. Generované konfigurace
používají ``/proxy/mcp/aggregate``; ten odpoví ``401`` s výzvou odkazující na
``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``. Karty
jednotlivých serverů používají ``/proxy/mcp/<server_id>``. URL s tokenem v cestě
fungují dál.

OAuth chrání i endpoint pro správu ``/mcp/management``. Metadata jeho chráněného
zdroje jsou na ``/.well-known/oauth-protected-resource/mcp/management``. Při
zapnutém OAuth mcprack také vytvoří vestavěný server katalogu
``mcprack-management``. Řídí se běžnými pravidly oprávnění a výběru a v agregátu
se objeví až poté, co si ho uživatel vybere. Autorizační server nabízí tyto další
scopes:

- ``mcprack:read``;
- ``mcprack:manage``;
- ``mcprack:admin:read``;
- ``mcprack:admin:write``.

Klienti, kteří používají jen běžné relé, dál žádají o ``mcp``. Řídicí klient
žádá o scopes pro správu, které potřebuje. Aby se zpřístupnily administrátorské
nástroje, musí účet stále být administrátorem. Generované konfigurace samostatnou
URL pro správu automaticky neobsahují. Chcete-li nástroje zpřístupnit přes
agregát, vyberte v katalogu ``mcprack-management``. Viz
:doc:`manage-with-ai-agent`.

Pravidla pro přesměrování
-------------------------

Dynamická registrace klientů je otevřená (specifikace MCP to umožňuje), proto
jsou omezeny adresy pro přesměrování, které si klient smí zaregistrovat:

- loopback adresy (``http://127.0.0.1:port/...``, ``localhost``),
- adresy ``https://`` hostitelů v ``OAUTH_ALLOWED_REDIRECT_HOSTS`` (výchozí
  ``claude.ai,claude.com``; ``*.example.com`` je povoleno),
- adresy začínající prefixem z ``OAUTH_ALLOWED_REDIRECT_PREFIXES`` (vlastní
  schémata desktopových aplikací).

Stránka se souhlasem ukazuje uživateli přesně, kam bude autorizační kód odeslán.

Tokeny a limity
---------------

- Přístupové tokeny platí ``OAUTH_ACCESS_TOKEN_EXPIRES`` sekund (výchozí 3600),
  obnovovací tokeny ``OAUTH_REFRESH_TOKEN_EXPIRES`` (30 dní). Tokeny se ukládají
  jako hashe.
- Uchovává se nejvýše ``OAUTH_MAX_CLIENTS`` (500) klientů. Nepoužití klienti se
  odstraňují po ``OAUTH_UNUSED_CLIENT_TTL_HOURS`` (24) a mohou být vyřazeni, aby
  se uvolnilo místo, nikdy však ti, kdo se zaregistrovali v posledních
  ``OAUTH_CLIENT_MIN_AGE_SECONDS`` (15 minut) nebo mají rozpracovanou
  autorizaci.
- Registrace je omezena četností na adresu klienta (u IPv6 na ``/64``):
  ``OAUTH_REGISTER_RATE_LIMIT``. Koordinovaná záplava z mnoha adres může tabulku
  klientů přesto zaplnit; pokud na tom záleží, omezte ``/oauth/register`` na
  reverzní proxy.
- Souhlas, registrace klienta i vydání tokenu se auditují. Stránka se souhlasem
  výslovně označuje scopes umožňující správu.

``mcprack user revoke-tokens USER`` zneplatní i tokeny OAuth.

Konektor hlásí, že se nemohl zaregistrovat
------------------------------------------

Hostovaný klient, například claude.ai, si pamatuje ID klienta, které si
zaregistroval. Pokud už server tohoto klienta nemá (jeho vlastník byl smazán,
databáze byla resetována nebo byl nepoužívaný klient uklizen poté, co zmizely
jeho tokeny), obnovení selže a opětovné připojení může skončit hlášením
„Couldn't register with … sign-in service“, aniž by klient vůbec zavolal
``/oauth/register``. Konektor odeberte a přidejte znovu se stejnou URL, pole
OAuth client ID ponechte prázdné, aby se klient zaregistroval úplně znovu.

Auditní záznam ukazuje, co se stalo: odmítnutá žádost o token se zapíše jako
``oauth_token_issued`` s výsledkem ``error`` a kódem chyby OAuth (např.
``invalid_client``) a každý klient odstraněný úklidem se zapíše jako
``oauth_client_removed`` s názvem a hostitelem přesměrování.
