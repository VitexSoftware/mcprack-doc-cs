Řešení potíží
=============

První kroky
-----------

.. code-block:: bash

   sudo systemctl status mcprack
   sudo journalctl -u mcprack -n 100 --no-pager
   sudo mcprack server test NAME --timeout 30
   sudo mcprack user config verify USER claude-code --base-url http://127.0.0.1:8912

Poslední příkaz otestuje mcprack bez reverzní proxy. Pokud funguje, ale totéž bez
``--base-url`` ne, je problém v proxy nebo v TLS.

Bez nástrojů mcpracku použijte :ref:`curl <verify-with-curl>`.

Služba se nespustí
------------------

``SECRET_KEY`` chybí, je zástupný, kratší než 32 znaků nebo příliš jednotvárný —
log řekne, co z toho. Vygenerujte nový:
``python3 -c "import secrets; print(secrets.token_hex(32))"``. Výměnu klíče
popisuje :doc:`../howto/rotate-secret-key`.

Nelze se přihlásit přes nešifrované HTTP
----------------------------------------

Cookie relace je ve výchozím stavu ``Secure`` a prohlížeč ji přes ``http://``
neposílá zpět. Předřaďte TLS, nebo v důvěryhodném intranetu nastavte
``SESSION_COOKIE_SECURE=false``.

Klient hlásí 401
----------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Situace
     - Příčina
   * - Bearer URL (``/proxy/mcp/<id>``) bez hlavičky
     - Chybí přihlašovací údaj. Nastavte ``MCPRACK_TOKEN`` tam, kde se klient
       spouští.
   * - Bearer, token odmítnut
     - Token potřebuje scope ``proxy:access`` a nesmí být vypršelý ani odvolaný
   * - URL s tokenem v cestě
     - Token vypršel (``PROXY_TOKEN_MAX_AGE_SECONDS``), byl odvolán, uživatel je
       zablokován, nebo byl vyměněn klíč bez ``SECRET_KEY_FALLBACKS``
   * - Claude Code ukazuje prázdnou proměnnou
     - Proměnná musí být exportovaná v prostředí, ze kterého se Claude Code
       spouští

.. _troubleshooting-no-tools:

Klient je připojen, ale neukazuje žádné nástroje
------------------------------------------------

Agregát vynechá každý server, který selže nebo do 10 sekund neodpoví. Selžou-li
všechny, odpovědí je platný prázdný seznam. Agregační proces si vlastní log
nevede, proto zkontrolujte servery jeden po druhém:

1. Ověřte každý server přes jeho samostatné relé a potom přímo:

   .. code-block:: bash

      sudo mcprack user config verify USER --server NAME
      sudo mcprack server test NAME --timeout 30

2. Pokud servery fungují, zopakujte ``tools/list`` (:ref:`verify-with-curl`).
   Nástroje, které se objeví až při dalším pokusu, ukazují na studený start:
   server může startovat déle, než agregát čeká.
3. Zkontrolujte, že stroj s mcprackem dosáhne na vlastní veřejnou adresu. Agregát
   se k serverům připojuje přes URL relé sestavené z ``PUBLIC_BASE_URL``, takže
   DNS, hairpin NAT, firewall nebo nedůvěryhodný certifikát mohou rozbít všechny:

   .. code-block:: bash

      curl -sS -o /dev/null -w '%{http_code}\n' https://mcprack.example.com/login

4. Ověřte, že se klient přihlásil jako očekávaný uživatel. Jiný účet má jiný
   výběr serverů. (Uživatel bez jediného použitelného serveru dostane ``403``,
   ne prázdný seznam.)
5. Po opravě klienta připojte znovu; prázdný seznam si mohl ponechat.

Token volajícího se serverům nepředává (:doc:`../concepts/relay-and-tokens`).

Klient hlásí 502 se zprávou
---------------------------

Zpráva uvádí třídu chyby (:doc:`../concepts/architecture`). Administrátor vidí
konec logu v auditním záznamu a v *Admin → Proxy instances*.

``exited early``
   Příkaz skončil hned po startu. Spusťte ho jako uživatel služby:
   ``sudo -u mcprack /usr/bin/mcp-server-X`` a přečtěte si chybu. Typicky chybí
   pythonová závislost nebo není nastavena povinná proměnná.

``serves no tools``
   Spustil se, ale spadl při načítání — obvykle kvůli špatnému přihlašovacímu
   údaji nebo URL. Zkontrolujte ``sudo mcprack server test NAME``.

``did not answer within ... s``
   Studený start pomalejší než ``MCP_PROXY_HANDSHAKE_TIMEOUT`` (15 s). Zvyšte ho.

``busy``
   Startuje mnoho serverů najednou; zkuste to znovu. Ladí se volbou
   ``MCP_COLD_START_CONCURRENCY``.

``refused by policy`` / "not permitted by the administrator's policy"
   Příkaz je v zakázaném adresáři nebo mimo ``ALLOWED_COMMAND_DIRS``
   (:doc:`../security/policies`).

``points at a backend address that is not allowed``
   URL serveru je link-local nebo adresa cloudových metadat.

Administrátor je přesměrován na nastavení dvoufaktorového ověření
-----------------------------------------------------------------

To způsobuje ``MFA_REQUIRED_FOR_ADMINS`` (:doc:`../security/two-factor`). Při
skriptovaném nastavování přes REST API s cookie relace přijde odpověď
``403 mfa_required``; použijte místo toho API token.

Objevuje se „Confirm your identity“
-----------------------------------

Relace se nepřihlásila ani nepotvrdila během ``ADMIN_REAUTH_SECONDS``
(:doc:`../security/reauthentication`).

Synchronizace konfigurace je odmítnuta
--------------------------------------

Návratový kód 3 znamená, že odpověď obsahovala něco, co klient nikdy nepřijme.
Zprávy uvádějí server a klíč. Pokud URL míří na jiný původ než ``MCPRACK_URL``,
nastavte ``MCPRACK_TRUSTED_ORIGINS`` (:doc:`../clients/mcprack-client`).

Chyby Vaultwardenu
------------------

Uživatelé vidí obecnou zprávu; příčina je v logu (``journalctl -u mcprack``).
``sudo mcprack secret backend`` ukáže používané úložiště. Selhávající přihlášení
``bw`` obvykle znamená chybný ``BW_CLIENTID``/``BW_CLIENTSECRET``/``BW_PASSWORD``
nebo nedostupný ``BW_SERVER``.

``Vaultwarden is busy (lock wait exceeded ... s)``
   Volání ``bw`` běží po jednom. Když se klient připojí, otevře všechny své
   servery najednou a poslední požadavky ve frontě to po ``BW_LOCK_TIMEOUT``
   vzdají. Klient hlásí vypršení času nebo 502. Spočítejte selhání:

   .. code-block:: bash

      journalctl -u mcprack --since -1h | grep -c "Vaultwarden is busy"

   Potom:

   - Zvyšte ``BW_ENV_CACHE_TTL`` (např. ``3600``), aby ``bw`` potřebovalo méně
     požadavků.
   - Zkontrolujte, že služba nenaráží na limit paměti
     (:ref:`install-resource-limits`). Uvolňování paměti zpomaluje každé volání
     ``bw``.
   - Ponechte ``BW_ENV_CACHE_STALE_GRACE`` větší než ``0``, aby se při zahlceném
     Vaultwardenu použily poslední známé údaje místo selhání.

Selhává ověření auditu
----------------------

Viz tabulka v :doc:`../security/audit-mirror`. ``TAMPERED LOG`` hned po změně
``SECRET_KEY`` znamená, že starý klíč chybí v ``SECRET_KEY_FALLBACKS``.
