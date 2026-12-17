Ověřování a relace
==================

Účty
----

**Lokální účty** fungují vždy. **LDAP / Active Directory** je volitelné
(``LDAP_ENABLED=true``): každý účet, který adresář ověří, vznikne při prvním
přihlášení a nemá přístup k žádnému serveru, dokud ho neudělíte (viz
:doc:`../concepts/access-control`).

.. code-block:: bash

   # /etc/mcprack/env
   LDAP_ENABLED=true
   LDAP_SERVER=ldaps://dc.example.com
   LDAP_BASE_DN=dc=example,dc=com
   LDAP_USER_OU=ou=Users,dc=example,dc=com
   LDAP_USER_FILTER=(sAMAccountName=%(user)s)
   LDAP_BIND_DN=cn=mcprack,ou=Service,dc=example,dc=com
   LDAP_BIND_PASSWORD=...
   LDAP_REQUIRED_GROUP=CN=mcprack-users,OU=Groups,DC=example,DC=com

- Používejte ``ldaps://`` nebo ``LDAP_STARTTLS=true``; certifikát adresáře se
  ověřuje (``LDAP_CA_FILE``, ``LDAP_TLS_VALIDATE``). Nešifrované ``ldap://``
  funguje dál, ale v logu se na něj upozorňuje: hesla z adresáře by šla po síti
  v čitelné podobě.
- ``LDAP_REQUIRED_GROUP`` omezí přihlášení na členy jedné skupiny (kontroluje se
  přes ``memberOf``).

Hesla
-----

Nově nastavovaná hesla musí mít alespoň ``PASSWORD_MIN_LENGTH`` (12) znaků a
nesmí být prázdná, běžně používaná, jednoduchou posloupností ani založená na
uživatelském jménu. Pravidlo platí všude, kde se heslo nastavuje: ve webovém
formuláři, REST API, CLI, při založení prvního administrátora i při obnově hesla.
Stávající hesla se nemění.

Omezování přihlášení
--------------------

Neúspěšná přihlášení se počítají v databázi, takže limity platí napříč všemi
pracovními procesy a přežijí restart:

- na **účet a adresu** (``LOGIN_MAX_FAILURES``, 5),
- na **účet** ze všech adres (``LOGIN_ACCOUNT_MAX_FAILURES``, 50),
- na **adresu** (``LOGIN_IP_MAX_FAILURES``, 30),

v okně ``LOGIN_FAILURE_WINDOW_SECONDS`` (900). Zablokovaný klíč čeká
``LOGIN_LOCK_BASE_SECONDS`` (30), pokaždé dvojnásobek až do
``LOGIN_LOCK_MAX_SECONDS`` (3600). Odpovědí je ``429`` s ``Retry-After``. Pokus
se započítá *dřív*, než se heslo zkontroluje, a neúspěchy cizího člověka zablokují
jen jeho vlastní adresu, ne skutečného majitele účtu. Stejná počítadla platí pro
kódy dvoufaktorového ověření, opětovné potvrzení hesla a každou další kontrolu
hesla. Zadané uživatelské jméno se do auditu nikdy nezapisuje (často je to heslo
vložené do špatného pole). V ``DEMO_MODE`` platí jen počítadlo na adresu.

Reverzní proxy by měla přidat vlastní limit (například fail2ban nad logem
Apache; gunicorn vidí jen ``127.0.0.1``).

Relace
------

Cookie relace je ``HttpOnly``, ``Secure`` a ``SameSite=Lax`` a platí
``SESSION_LIFETIME_SECONDS`` (8 hodin). Nese *verzi relací* účtu; změnou verze
skončí všechny relace daného účtu na serveru. Děje se to při: odhlášení z menu
(POST ukončí **všechny** relace účtu; prosté ``GET /logout`` jen tento
prohlížeč), změně hesla, zablokování účtu, zneplatnění jeho tokenů a zapnutí či
vypnutí dvoufaktorového ověření. Při každém přihlášení vzniká nová relace; nic,
co do staré vložil návštěvník, nepřežije kromě jazyka.

Obnova hesla
------------

Je-li nastaven ``SMTP_HOST``, funkce *Forgot password* pošle e-mailem odkaz
platný ``PASSWORD_RESET_MAX_AGE_SECONDS`` (1 hodina). Odkaz se sestavuje
z ``PUBLIC_BASE_URL`` (nikdy z hlavičky ``Host`` požadavku), token obsahuje otisk
současného hesla, takže funguje jen jednou, a odpověď neprozradí, zda adresa
existuje. Obnova hesla **neobchází** dvoufaktorové ověření.

Hostitelé a proxy
-----------------

Nastavte ``PUBLIC_BASE_URL``. mcprack pak přijímá jen tohoto hostitele (další
přidáte přes ``TRUSTED_HOSTS``) a na neznámý ``Host`` odpoví prostým ``400``.
gunicorn naslouchá na ``127.0.0.1`` a mcprack důvěřuje přesně **jednomu** kroku
proxy pro ``X-Forwarded-For/-Proto/-Host/-Prefix``; ukázkový virtual host
všechny takové hlavičky poslané klientem odstraňuje. Předaný prefix, který není
obyčejnou cestou (``//evil.example``), se zahodí.
