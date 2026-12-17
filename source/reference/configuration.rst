Přehled konfigurace
===================

Všechna nastavení jsou proměnné prostředí v ``/etc/mcprack/env`` (řádky
``KEY=value``; hodnoty s mezerami nebo ``$`` dejte do uvozovek). Po změně službu
restartujte: ``sudo systemctl restart mcprack``. Výchozí hodnoty jsou uvedeny
v závorkách.

Základ
------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``SECRET_KEY``
     - Podepisuje relace, relay tokeny a odkazy pro obnovu hesla; slouží jako klíč
       místního úložiště tajemství a zrcadla auditu. Musí mít alespoň 32 znaků a
       nesmí to být zástupná hodnota, jinak služba odmítne nastartovat.
   * - ``SECRET_KEY_FALLBACKS``
     - Staré klíče, které zůstávají platné, oddělené čárkou (:doc:`../howto/rotate-secret-key`)
   * - ``SQLALCHEMY_DATABASE_URI``
     - Databáze (nastaví ji instalátor; výchozí je SQLite)
   * - ``PUBLIC_BASE_URL``
     - Veřejná adresa; používá se v odkazech pro obnovu hesla, v metadatech OAuth a
       jako přijímaný ``Host``
   * - ``TRUSTED_HOSTS``
     - Další přijímaná jména hostitele (oddělená čárkou)
   * - ``GUNICORN_BIND``
     - (``127.0.0.1:8912``) Kde naslouchá gunicorn; jak to změnit pro konkrétní
       hostitel, viz :doc:`../howto/change-listen-address`
   * - ``GUNICORN_THREADS``
     - (``8``) Počet vláken na worker
   * - ``SESSION_COOKIE_SECURE``
     - (``true``) Na ``false`` nastavte jen u intranetových instalací po čistém HTTP
   * - ``SESSION_LIFETIME_SECONDS``
     - (``28800``) Délka relace
   * - ``MAX_CONTENT_LENGTH``
     - (``2097152``) Limit velikosti těla požadavku
   * - ``DEMO_MODE``, ``DEMO_USERNAME``, ``DEMO_PASSWORD``
     - Režim veřejného dema (:doc:`../security/internet-checklist`)

Branding
--------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``MASCOT_IMAGE``
     - (``/static/caterpillar-small.png``) Maskot v prázdných stavech a na
       přihlašovacích stránkách. Hodnota se používá přímo jako ``<img src>``;
       vlastní obrázek uložte do ``/usr/lib/mcprack/mcprack/static/`` a odkažte
       se na něj jako ``/static/<soubor>``.
   * - ``MASCOT_HERO_IMAGE``
     - (``/static/caterpillar-hero.png``) Velký maskot na přihlašovací a chybové
       stránce.

Účty a přihlašování
-------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``PASSWORD_MIN_LENGTH``
     - (``12``)
   * - ``LOGIN_MAX_FAILURES``
     - (``5``) na účet a adresu
   * - ``LOGIN_ACCOUNT_MAX_FAILURES``, ``LOGIN_IP_MAX_FAILURES``
     - (``50``, ``30``) na účet, na adresu
   * - ``LOGIN_FAILURE_WINDOW_SECONDS``
     - (``900``)
   * - ``LOGIN_LOCK_BASE_SECONDS``, ``LOGIN_LOCK_MAX_SECONDS``
     - (``30``, ``3600``)
   * - ``LOGIN_THROTTLE_ENABLED``
     - (``true``)
   * - ``LOGIN_RATE_LIMIT``, ``PASSWORD_RESET_RATE_LIMIT``
     - Limity Flask-Limiteru na worker (``10 per minute;50 per hour``,
       ``5 per minute;20 per hour``)
   * - ``RATELIMIT_STORAGE_URI``
     - (``memory://``)
   * - ``LDAP_ENABLED``, ``LDAP_SERVER``, ``LDAP_BASE_DN``, ``LDAP_USER_OU``,
       ``LDAP_USER_FILTER``, ``LDAP_BIND_DN``, ``LDAP_BIND_PASSWORD``
     - Nastavení adresáře (:doc:`../security/authentication`)
   * - ``LDAP_STARTTLS``, ``LDAP_CA_FILE``, ``LDAP_TLS_VALIDATE``, ``LDAP_REQUIRED_GROUP``
     - TLS a omezení na skupinu
   * - ``SMTP_HOST``, ``SMTP_PORT``, ``SMTP_USERNAME``, ``SMTP_PASSWORD``,
       ``SMTP_USE_TLS``, ``SMTP_FROM``
     - Pošta pro obnovu hesla
   * - ``PASSWORD_RESET_MAX_AGE_SECONDS``
     - (``3600``)
   * - ``MFA_REQUIRED_FOR_ADMINS``
     - (``true``)
   * - ``MFA_ISSUER``, ``MFA_PENDING_SECONDS``, ``MFA_RECOVERY_CODE_COUNT``
     - (``mcprack``, ``300``, ``10``)
   * - ``ADMIN_REAUTH_SECONDS``
     - (``600``) Jak čerstvé musí být potvrzení u nebezpečných akcí správce; ``0`` =
       vypnuto

Přístup, tokeny a OAuth
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``STRICT_SERVER_PERMISSIONS``
     - (``true``) Uživatel bez udělených oprávnění nevidí žádný server
   * - ``PROXY_TOKEN_MAX_AGE_SECONDS``
     - Životnost tokenů v cestě (nenastaveno = bez expirace; nové instalace: 90 dní)
   * - ``PROXY_BEARER_ENABLED``
     - (``true``) Relay cesta s ověřením Bearer a API tokeny se scope
       ``proxy:access``
   * - ``API_TOKEN_DEFAULT_EXPIRY_DAYS``
     - (``90``) ``0`` = tokeny ve výchozím stavu neexpirují
   * - ``OVERRIDE_UNDECLARED_KEYS``
     - (``credentials``) nebo ``any``
   * - ``OAUTH_ENABLED``
     - (``false``)
   * - ``OAUTH_ACCESS_TOKEN_EXPIRES``, ``OAUTH_REFRESH_TOKEN_EXPIRES``
     - (``3600``, ``2592000``) sekund
   * - ``OAUTH_ALLOWED_REDIRECT_HOSTS``, ``OAUTH_ALLOWED_REDIRECT_PREFIXES``
     - (``claude.ai,claude.com``, prázdné)
   * - ``OAUTH_MAX_CLIENTS``, ``OAUTH_UNUSED_CLIENT_TTL_HOURS``,
       ``OAUTH_CLIENT_MIN_AGE_SECONDS``
     - (``500``, ``24``, ``900``)
   * - ``OAUTH_TOKEN_RATE_LIMIT``, ``OAUTH_REGISTER_RATE_LIMIT``
     - (``30 per minute``, ``10 per minute;100 per hour``)

Servery, procesy a politiky
---------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``FASTMCP_BIN``
     - Cesta k ``fastmcp``, pokud není v ``PATH``
   * - ``MCP_PROXY_HANDSHAKE_TIMEOUT``
     - (``15``) Kolik sekund má čerstvě spuštěný proces na odpověď na ``initialize``
   * - ``MCP_PROXY_USER_REQUEST_TIMEOUT_MAX``
     - (``900``) Horní mez (v sekundách) časového limitu požadavku, který si uživatel
       nastaví na stránce serveru (limit reverzní proxy ponechte alespoň stejně
       vysoký)
   * - ``MCP_COLD_START_CONCURRENCY``, ``MCP_COLD_START_WAIT``
     - (``3``, ``10``) Počet současně startujících serverů na worker; kolik sekund
       čekat na volné místo
   * - ``MCP_CHILD_ENV_ALLOW``
     - Další názvy proměnných, které smí spuštěný proces zdědit (tajemství nikdy)
   * - ``ALLOWED_COMMAND_DIRS``
     - Striktní seznam povolených příkazů (prázdné = vypnuto)
   * - ``COMMAND_ALLOW_VOLATILE_DIRS``
     - (``false``) Povolit příkazy v ``/tmp`` apod. (vývoj)
   * - ``BACKEND_ALLOW_LINK_LOCAL``
     - (``false``) Povolit link-local URL backendů
   * - ``INSTALL_REQUIRE_PINNED``, ``INSTALL_ALLOW_SOURCE_BUILDS``
     - (``true``, ``false``) Pravidla instalátoru balíčků

Tajemství
---------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``BW_SERVER``, ``BW_CLIENTID``, ``BW_CLIENTSECRET``, ``BW_PASSWORD``
     - Připojení k Vaultwardenu; prázdný ``BW_SERVER`` = místní šifrované úložiště
   * - ``BW_ITEM_PREFIX``
     - (``MCP-``)
   * - ``BW_BIN``
     - (``/usr/bin/bw``)
   * - ``BW_COMMAND_TIMEOUT``, ``BW_LOCK_TIMEOUT``, ``BW_ENV_CACHE_TTL``
     - (``12``, ``20``, ``60``) sekund. Uložení tajemství v mcpracku smaže jeho
       položku z mezipaměti, takže dlouhý ``BW_ENV_CACHE_TTL`` (např. ``3600``) je
       bezpečný a šetří volání ``bw``.
   * - ``BW_ENV_CACHE_STALE_GRACE``
     - (``86400``) sekund. Když se Vaultwardenu nelze zeptat (překročené čekání na
       zámek, ``bw`` vypršel časový limit, server neběží), použijí se místo selhání
       požadavku přihlašovací údaje, které expirovaly nejvýše před touto dobou.
       ``0`` to vypíná.

Audit a monitoring
------------------

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Proměnná
     - Význam
   * - ``AUDIT_RETENTION_DAYS``
     - (``90``)
   * - ``AUDIT_MIRROR_ENABLED``, ``AUDIT_MIRROR_STDERR``
     - (``true``, ``true``)
   * - ``AUDIT_LOG_FILE``
     - Nenastaveno: ``/var/log/mcprack/audit.log``, je-li zapisovatelný; dále cesta,
       nebo ``off``
   * - ``MONITORING_TOKEN``, ``MONITORING_USER_ID``, ``MONITORING_CACHE_TTL``
     - ``/health/servers`` (:doc:`../howto/monitoring`)
   * - ``OTEL_ENABLED``, ``OTEL_EXPORTER_OTLP_ENDPOINT``, ``OTEL_SERVICE_NAME``,
       ``OTEL_EXPORTER_OTLP_PROTOCOL``, ``OTEL_TRACES_SAMPLER``,
       ``OTEL_TRACE_UI_URL_TEMPLATE``
     - OpenTelemetry
