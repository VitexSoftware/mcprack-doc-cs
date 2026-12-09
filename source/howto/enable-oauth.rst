Povolení OAuth pro MCP
======================

With OAuth, MCP clients such as Claude sign in themselves and hold revocable
Bearer tokens instead of a secret in a URL.

.. code-block:: bash

   # /etc/mcprack/env
   OAUTH_ENABLED=true
   PUBLIC_BASE_URL=https://mcprack.example.com

# /etc/mcprack/env
OAUTH_ENABLED=true
PUBLIC_BASE_URL=https://mcprack.example.com
mcprack slouží následně dokumenty objevování (``/.well-known/oauth-protected-resource``, ``/.well-known/oauth-authorization-server``) a koncektů ``/oauth/authorize``, ``/oauth/token``, ``/oauth/register`` a ``/oauth/revoke``. Generované konfigurace používají ``/proxy/mcp/aggregate``; odpovídá ``401`` s výzvou ukazující cestu ``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``. Jednotlivé karty serverů používají ``/proxy/mcp/<server_id>``. Adresy s tokenizací cesty se stále fungují.
OAuth chrání i koncovku správy ``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``. Metadata ochrany zdroje se nacházejí v
``/proxy/mcp/<server_id>``. Server autorizace nabízí tyto další oprávnění:

``/mcp/management``;
``mcprack:manage``;
``/.well-known/oauth-protected-resource/mcp/management``;
``mcprack-management``.
Klienti běžného relay přenosu stále žádají ``mcp``. Při zapnutí OAuth mcprack
zajistí vestavěnou katalogovou položku ``mcprack-management``; podléhá běžným
ACL a musí ji uživatel vybrat. Správní nástroje se připojí do agregátu pouze po
jejím výběru a na základě role i rozsahů tokenu. Samostatný záznam se automaticky
nevkládá do každé generované konfigurace. Viz :doc:`manage-with-ai-agent`.
Zásady přesměrování
Registrované adresy klienta jsou omezené dynamickým registrovaním klienta, protože dovoluje MCP standard.

- Adresy loopback (``mcprack-management``, ``http://127.0.0.1:port/...``),
- ``localhost`` adresy hostů v ``https://`` (výchozí ``OAUTH_ALLOWED_REDIRECT_HOSTS``; ``claude.ai,claude.com`` je povolen),
- adresy začínající předponou z ``mcprack:admin:read`` (vlastní schémata desktopových aplikací).
- Stránka svolení zobrazuje uživateli přesně, kam bude odesláno autorizační kód.

Tokeny a limity
client requests the management scopes it needs. The account must still be an
administrator before administrator tools are made available. Generated
configurations do not include a separate management URL automatically. Select
``mcprack-management`` in the catalog to expose its tools through the aggregate.
See :doc:`manage-with-ai-agent`.

Svolení, registrace klienta a vydávání tokenů jsou auditovány. Stránka svolení explicitně identifikuje oprávnění schopná správy.
--------------------------------------------------------------------------------------------------------------------------------

``OAUTH_REGISTER_RATE_LIMIT`` odstraňuje také tokeny OAuth.
redirect addresses a client may register are limited:

- loopback addresses (``http://127.0.0.1:port/...``, ``localhost``),
- ``https://`` addresses of hosts in ``OAUTH_ALLOWED_REDIRECT_HOSTS`` (default
  ``claude.ai,claude.com``; ``*.example.com`` is allowed),
- addresses starting with a prefix in ``OAUTH_ALLOWED_REDIRECT_PREFIXES``
  (custom schemes of desktop applications).

The consent page shows the user exactly where the authorization code will be sent.

Tokens and limits
-----------------

- Access tokens last ``OAUTH_ACCESS_TOKEN_EXPIRES`` seconds (default 3600),
  refresh tokens ``OAUTH_REFRESH_TOKEN_EXPIRES`` (30 days). Tokens are stored as
  hashes.
- At most ``OAUTH_MAX_CLIENTS`` (500) clients are kept. Unused clients are removed
  after ``OAUTH_UNUSED_CLIENT_TTL_HOURS`` (24) and may be evicted to make room, but
  never one registered in the last ``OAUTH_CLIENT_MIN_AGE_SECONDS`` (15 minutes)
  or one with a pending authorization.
- Registration is rate limited per client address (per ``/64`` for IPv6):
  ``OAUTH_REGISTER_RATE_LIMIT``. A coordinated flood from many addresses can still
  fill the client table; restrict ``/oauth/register`` at the reverse proxy if that
  matters.
- Consent, client registration and token issue are audited. The consent page
  explicitly identifies management-capable scopes.

``mcprack user revoke-tokens USER`` revokes OAuth tokens too.

Konektor hlásí, že se „nemohl zaregistrovat“
--------------------------------------------

Hostovaný klient, například claude.ai, si pamatuje ID klienta, které si
zaregistroval. Pokud ho server už nemá (vlastník byl smazán, databáze byla
obnovena nebo nepoužívaný klient byl uklizen poté, co zmizely jeho tokeny),
obnova tokenu selže a nové připojení může skončit hláškou „Couldn't register with
… sign-in service“, aniž by klient vůbec zavolal ``/oauth/register``. Konektor
odeberte a přidejte znovu se stejnou adresou a prázdným OAuth client ID, aby se
klient zaregistroval od začátku.

Co se stalo, ukáže auditní log: odmítnutý požadavek na token se zapíše jako
``oauth_token_issued`` s výsledkem ``error`` a chybovým kódem OAuth (např.
``invalid_client``) a každý klient odstraněný úklidem jako
``oauth_client_removed`` s jeho jménem a hostitelem pro přesměrování.
