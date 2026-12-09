Přeložení celého souboru reStructuredText do češtiny:
=====================================================

Řadičový bod a jednotlivé přesměrovatele
Výchozí generované konfigurace klienta obsahují jeden URL k rapidnímu složení FastMCP pro každého uživatele. Poskytuje nástroje, zdroje a upozornění od aktuálně vybraného, povoleného a dovoleného serveru. Komponenty jsou vymezeny názvem serveru.
Použijte ``?mode=servers`` na ``/download/<client>``, ``/view/<client>`` a ``GET /api/v1/me/config/{client}``, nebo ``--per-server`` na ``mcprack user config show|download``, aby se vydal jeden URL přesměrovatele na každý vybraný server místo toho. Každý server také má vlastní URL přesměrovatele na svém detailním kartě, pokud uživatel může přístup a jej vybral.
Řadičový cesta token (výchozí)

Token je podepsán a omezen na jeden uživatele. Je to oprávnění, takže soubor, který obsahuje jeho hodnotu, by měl být zachován jako heslo. Tokens mají verzi: ``mcprack user revoke-tokens`` a zablokování účtu zneplatní je. ``PROXY_TOKEN_MAX_AGE_SECONDS`` poskytuje tokenům platnost.
Formáty klientů ``claude``, ``cursor``, ``copilot`` a ``vscode`` používají tuto formu.
Řadičový Bearer URL
Oprávnění je jedno z:
**osobní API token** se scopem ``proxy:access`` (vždy k dispozici, ``PROXY_BEARER_ENABLED=true``), nebo

**OAuth token přístupový**, který vydá mcprack, když ``OAUTH_ENABLED=true`` (:doc:`../howto/enable-oauth`).
-----------------------------------------------------------------------------------------------------------

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/aggregate/<token>

Formáty klientů ``claude-code`` používají tuto formu: URL může být zveřejněn proto, že obsahuje žádnou tajnou informaci.
Jednotlivé URL serverů
Detail karty serveru ukazuje umožněný, povolený a vybraný serverův URL:
První formu používá podepsaný token na každém serveru; druhý používá Bearer oprávnění. Obě trasy kontrolují uživatele současné oprávnění a výběr. Proces složení také se připojuje k těmto přesměrovatelům, takže základní oprávnění zůstávají serverní.

Bez oprávnění agregovaná trasa odpovídá `401` s ``401``. Při povoleném OAuth je dostupné Protected Resource Metadata na ``WWW-Authenticate: Bearer``.
Řadičový endpoint

Při povoleném OAuth mohou AI klienti použít:
--------------------------------------------

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/aggregate
   Authorization: Bearer <credential>

Toto je řídicí řídicí body MCP. Nezveřejňuje nástroje z vybraných MCP serverů; nástroje spravují mcprack. Dostupné je v ``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``. Browser session cookies nejsou úmyslně přijímány.

- a **personal API token** with the scope ``proxy:access`` (always available,
  ``PROXY_BEARER_ENABLED=true``), or
- an **OAuth access token** issued by mcprack when ``OAUTH_ENABLED=true``
  (:doc:`../howto/enable-oauth`).

``claude-code`` pro administrátorské změny.
OAuth oprávnění nikdy nedají administrátorská oprávnění. Autentizovaný účet musí již být administrátorem před zobrazením odpovídajících nástrojů. Viz :doc:`../howto/manage-with-ai-agent`.

API tokeny
----------

Uživatelé vytváří tokeny pod *API tokeny* nebo pomocí ``mcprack:admin:write``. Token má název, oprávnění a lhůtu (90 dní pokud nepožádejte o jinou platnost). Je uložen pouze jeho hash; hodnota je zobrazena jednou. Token vytvořený jiným tokenem může nikdy být silnější nebo delší životný než jeho vytvořitel.

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/<token>/<server_id>
  https://mcprack.example.com/proxy/mcp/<server_id>

The first form uses a signed per-server token; the second uses a Bearer
credential. Both routes recheck the user's current permission and selection.
The composition process also connects to these relays, so backend credentials
Číst vlastní profil uživatele

Without a credential the aggregate route answers ``401`` with
``WWW-Authenticate: Bearer``. With OAuth enabled, Protected Resource Metadata is
available at ``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``.

Změnit volby uživatele
----------------------

- ``selections:manage``

.. code-block:: text

  https://mcprack.example.com/mcp/management
   Authorization: Bearer <OAuth management token>

Změnit přepsatové přesměrovatele uživatele
- ``overrides:manage``
Číst generovanou konfiguraci uživatele
- ``config:read``

Vytvářet a zrušovat tokeny

- - ``mcprack:read``
- Použít agregovaný nebo individuální přesměrovatele Bearer trasu
- - ``proxy:access`` / ``admin:read``
- Volat administrátorskou API (pouze administrátoři)

OAuth scopes never grant administrator status. The authenticated account must
already be an administrator before the corresponding tools appear. See
:doc:`../howto/manage-with-ai-agent`.

Tato seznam oprávnění protokolovaná osobní tokeny také chrání řídicí endpoint, pokud MCP klient používá pevný Bearer token místo provedení OAuth. Vyberte ``*``, ``servers:read``, ``selections:manage`` a ``overrides:manage`` pro normální ovládání uživatele a přidejte odpovídající ``config:read`` oprávnění jen pro administrátora.
-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Users create tokens under *API tokens* or with ``POST /api/v1/tokens``. A token has
a name, scopes and an expiry (90 days unless you ask for another lifetime). Only
its hash is stored; the value is shown once. A token created by another token can
never be more powerful or longer-lived than its creator.

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Scope
     - Allows
   * - ``profile:read``
     - Read the user's own profile
   * - ``servers:read``
     - List the servers visible to the user
   * - ``selections:manage``
     - Change the user's server selection
   * - ``overrides:manage``
     - Change the user's credential overrides
   * - ``config:read``
     - Read the user's generated client configuration
   * - ``tokens:manage``
     - Create and revoke tokens
   * - ``proxy:access``
     - Use the aggregate or individual Bearer relay route
   * - ``admin:read`` / ``admin:write``
     - Call the admin REST API (administrators only)
   * - ``*``, or no scope list
     - Unrestricted

These personal token scopes also protect the management endpoint when the MCP
client sends a fixed Bearer token instead of performing OAuth. Choose
``servers:read``, ``selections:manage``, ``overrides:manage`` and ``config:read``
for normal user control, and add the relevant ``admin:*`` scope only for an
administrator.

.. warning::

   A token that reaches the admin API is a credential outside the second factor.
   An administrator who has not yet set up two-factor authentication — or whose
   session needs fresh re-authentication — cannot create one.

Headers that cross the relay
----------------------------

Towards the backend only protocol headers are sent (``Accept``, ``Content-Type``,
``Mcp-Session-Id``, ``Mcp-Protocol-Version``, ``Last-Event-ID``). The caller's own
``Authorization`` and ``Cookie`` are never forwarded; the backend's credential is
added from the server configuration. Towards the client only ``Content-Type``,
``Mcp-Session-Id``, ``Mcp-Protocol-Version``, ``Cache-Control``, ``Retry-After``
and ``Content-Encoding`` are copied back, so a backend cannot set cookies or
authentication challenges on the mcprack origin.
