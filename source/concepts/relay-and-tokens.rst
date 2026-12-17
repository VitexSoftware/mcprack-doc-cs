Agregovaný endpoint a jednotlivá relé
=====================================

Generované konfigurace klientů ve výchozím stavu obsahují jednu URL kompozice
FastMCP pro daného uživatele. Zpřístupňuje nástroje, zdroje a prompty ze serverů,
které má uživatel právě vybrané, zapnuté a povolené. Komponenty jsou rozlišeny
jmennými prostory podle názvu serveru.

Pokud chcete místo toho jednu URL relé na každý vybraný server, přidejte
``?mode=servers`` k ``/download/<client>``, ``/view/<client>`` a
``GET /api/v1/me/config/{client}``, nebo ``--per-server`` k
``mcprack user config show|download``. Každý server má také vlastní URL relé na
své kartě, pokud k němu uživatel má přístup a vybral si ho.

Agregát s tokenem v cestě (výchozí)
-----------------------------------

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/aggregate/<token>

Token je podepsaný a platí pro jednoho uživatele. *Je* to přihlašovací údaj,
takže se souborem, který ho obsahuje, zacházejte jako s heslem. Tokeny mají
verzi: ``mcprack user revoke-tokens`` i zablokování účtu je zneplatní.
``PROXY_TOKEN_MAX_AGE_SECONDS`` dává novým tokenům omezenou životnost.

Tento tvar používají formáty klientů ``claude``, ``cursor``, ``copilot`` a
``vscode``.

Agregovaná URL s Bearer údajem
------------------------------

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/aggregate
   Authorization: Bearer <credential>

Údajem je jedno z:

- **osobní API token** se scope ``proxy:access`` (dostupné vždy,
  ``PROXY_BEARER_ENABLED=true``), nebo
- **přístupový token OAuth** vydaný mcprackem při ``OAUTH_ENABLED=true``
  (:doc:`../howto/enable-oauth`).

Tento tvar používá formát ``claude-code``: URL lze uložit do repozitáře, protože
neobsahuje žádné tajemství.

URL jednotlivých serverů
------------------------

Karta serveru ukazuje URL povoleného, zapnutého a vybraného serveru:

.. code-block:: text

  https://mcprack.example.com/proxy/mcp/<token>/<server_id>
  https://mcprack.example.com/proxy/mcp/<server_id>

První tvar používá podepsaný token pro daný server, druhý Bearer údaj. Obě cesty
znovu ověřují aktuální oprávnění i výběr uživatele. Na tato relé se připojuje
i kompoziční proces, takže přihlašovací údaje backendů zůstávají na serveru.

Bez přihlašovacího údaje odpovídá agregovaná cesta ``401`` s hlavičkou
``WWW-Authenticate: Bearer``. Při zapnutém OAuth jsou metadata chráněného zdroje
dostupná na ``/.well-known/oauth-protected-resource/proxy/mcp/aggregate``.

Endpoint pro správu
-------------------

Při zapnutém OAuth mohou AI klienti používat:

.. code-block:: text

  https://mcprack.example.com/mcp/management
   Authorization: Bearer <OAuth management token>

Jde o řídicí MCP endpoint. Nezpřístupňuje nástroje vybraných MCP serverů; jeho
nástroje spravují samotný mcprack. Metadata jsou na
``/.well-known/oauth-protected-resource/mcp/management``. Cookies relace
z prohlížeče se záměrně nepřijímají.

Scopes pro správu:

- ``mcprack:read`` pro profil, katalog a generovanou konfiguraci;
- ``mcprack:manage`` pro odběry a osobní konfiguraci;
- ``mcprack:admin:read`` pro administrátorské operace jen pro čtení;
- ``mcprack:admin:write`` pro administrátorské změny.

OAuth scopes nikdy neudělují roli administrátora. Ověřený účet už musí být
administrátorem, jinak se příslušné nástroje vůbec neobjeví. Viz
:doc:`../howto/manage-with-ai-agent`.

API tokeny
----------

Uživatelé vytvářejí tokeny v *API tokens* nebo přes ``POST /api/v1/tokens``. Token
má název, scopes a dobu platnosti (90 dní, pokud nezvolíte jinou). Ukládá se jen
jeho hash; hodnota se zobrazí jednou. Token vytvořený jiným tokenem nikdy nemůže
být mocnější ani platit déle než ten, kterým byl vytvořen.

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Scope
     - Dovoluje
   * - ``profile:read``
     - Číst vlastní profil
   * - ``servers:read``
     - Vypsat servery viditelné uživateli
   * - ``selections:manage``
     - Měnit výběr serverů
   * - ``overrides:manage``
     - Měnit vlastní přihlašovací údaje
   * - ``config:read``
     - Číst vygenerovanou konfiguraci klienta
   * - ``tokens:manage``
     - Vytvářet a rušit tokeny
   * - ``proxy:access``
     - Používat agregované nebo jednotlivé Bearer relé
   * - ``admin:read`` / ``admin:write``
     - Volat administrátorské REST API (jen administrátoři)
   * - ``*`` nebo žádný seznam scopes
     - Bez omezení

Stejné scopes osobních tokenů chrání i endpoint pro správu, pokud MCP klient
posílá pevný Bearer token místo průchodu OAuth. Pro běžnou uživatelskou správu
zvolte ``servers:read``, ``selections:manage``, ``overrides:manage`` a
``config:read``; odpovídající scope ``admin:*`` přidejte jen administrátorovi.

.. warning::

   Token s přístupem k administrátorskému API je přihlašovací údaj mimo druhý
   faktor. Administrátor, který ještě nemá nastavené dvoufaktorové ověření — nebo
   jehož relace vyžaduje čerstvé opětovné ověření — takový token vytvořit nemůže.

Hlavičky procházející relé
--------------------------

Směrem k backendu se posílají jen hlavičky protokolu (``Accept``,
``Content-Type``, ``Mcp-Session-Id``, ``Mcp-Protocol-Version``,
``Last-Event-ID``). ``Authorization`` a ``Cookie`` volajícího se nikdy
nepředávají; údaj pro backend se doplní z konfigurace serveru. Směrem ke klientovi
se kopírují jen ``Content-Type``, ``Mcp-Session-Id``, ``Mcp-Protocol-Version``,
``Cache-Control``, ``Retry-After`` a ``Content-Encoding``, takže backend nemůže na
původu mcpracku nastavit cookies ani výzvy k ověření.
