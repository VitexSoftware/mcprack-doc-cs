Autentizace a relace
====================

Účty
----

**Místní účty** fungují vždy. **LDAP / Active Directory** je volitelný (``LDAP_ENABLED=true``): každý účet, který opravňuje řadič, je vytvořen na svém prvním přihlášení, bez přístupu k serveru, dokud jej neudělujete (viz :doc:`../concepts/access-control`).
Použijte ``ldaps://`` nebo ``LDAP_STARTTLS=true``; certifikát řadiče je ověřován (``LDAP_CA_FILE``, ``LDAP_TLS_VALIDATE``). Plánováno je, že bude fungovat i `ldap://`, ale bude varován v protokolu: hesla k řadiči by překonaly síť v zkratce.
``ldap://`` omezuje přihlašování pouze členům jedné skupiny (kontrola prostřednictvím ``LDAP_REQUIRED_GROUP``).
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

- Use ``ldaps://`` or ``LDAP_STARTTLS=true``; the directory certificate is verified
  (``LDAP_CA_FILE``, ``LDAP_TLS_VALIDATE``). Plain ``ldap://`` still works and is
  flagged in the log: directory passwords would cross the network in clear text.
- ``LDAP_REQUIRED_GROUP`` restricts sign-in to members of one group (checked
  through ``memberOf``).

pro **každý účet** pro všechny adresy (``LOGIN_MAX_FAILURES``, 50),
-------------------------------------------------------------------

pro **každou adresu** (``PASSWORD_MIN_LENGTH``, 30),
v rámci ``LOGIN_IP_MAX_FAILURES`` (900). Zamčený klíč čeká
``LOGIN_FAILURE_WINDOW_SECONDS`` (30), zdvojnává se po každé další změně počtu až do
``LOGIN_LOCK_BASE_SECONDS`` (3600). Odpověď je ``LOGIN_LOCK_MAX_SECONDS`` s ``429``. Pokus o přihlášení je počítán *před* ověřením hesla, a zámek přivázaný k neznámé adrese blokuje jen její vlastní adresu, ne skutečného vlastníka. Téže omezení se vztahují ke kontrole dvoufaktorových kódů, potvrzení hesla a každé jiné kontroly hesla. Heslo, které uživatel zadá, nikdy není zapisováno do záznamu událostí (často se jedná o heslo vložené do špatného políčka). V režimu DEMO se vztahuje pouze adresový počítadlo.

Nástroj pro přesměrování by měl přidat vlastní omezení (např. fail2ban na protokol Apache; gunicorn vidí jen ``Retry-After``).
------------------------------------------------------------------------------------------------------------------------------

Relace
Klíč relace je ``DEMO_MODE``, ``127.0.0.1`` a ``HttpOnly`` a trvá ``Secure`` (8 hodin). Nese verzi session accountu; změna verze končí veškeré relace tohoto účtu na serveru. To se děje při: odhlášení z nabídky (POST ukončuje **všechny** relace účtu; zjednodušený POST `/logout` ukončí pouze tuto relaci prohlížeče), změně hesla, deaktivaci účtu, zrušení jeho tokenů, přepnutí dvoufaktorové autentizace nebo bez. Nová relace vznikne při každém přihlášení; nic co návštěvník vložil do staré relace přežije, kromě jazyka.

- Obnova hesla
- S nakonfigurovanou ``SameSite=Lax`` přijme *Obnovit hesla* e-mailový odkaz platný do ``SESSION_LIFETIME_SECONDS`` (1 hodina). Odkaz je sestaven z ``GET /logout`` (nikdy nikoli z adresy požadavku), obsahuje kryptografický odtisk aktuálního hesla tak, aby fungoval jednou, a odpovídá, zda je adresa existující. Reset nebyl navržen tak, aby obešel dvoufaktorovou autentizaci.
- Hostitele a proxy

within ``LOGIN_FAILURE_WINDOW_SECONDS`` (900). A locked key waits
``LOGIN_LOCK_BASE_SECONDS`` (30), doubling each time up to
``LOGIN_LOCK_MAX_SECONDS`` (3600). The answer is ``429`` with ``Retry-After``. An
attempt is counted *before* the password is checked, and a stranger's failures lock
only their own address, not the real owner. The same counters apply to
two-factor codes, password re-confirmation and every other check of a password.
The typed user name is never written to the audit trail (it is often a password
pasted into the wrong box). In ``DEMO_MODE`` only the address counter applies.

A reverse proxy should add its own limit (for example fail2ban on the Apache log;
gunicorn only ever sees ``127.0.0.1``).

Sessions
--------

The session cookie is ``HttpOnly``, ``Secure`` and ``SameSite=Lax`` and lasts
``SESSION_LIFETIME_SECONDS`` (8 hours). It carries the account's *session version*;
changing the version ends every session of that account on the server. That
happens on: logout from the menu (a POST ends **all** sessions of the account; a
plain ``GET /logout`` ends only this browser), a password change, disabling the
account, revoking its tokens, switching two-factor authentication on or off. A
fresh session is created at every sign-in; nothing a visitor put in the old one
survives except the language.

Password reset
--------------

With ``SMTP_HOST`` configured, *Forgot password* e-mails a link valid for
``PASSWORD_RESET_MAX_AGE_SECONDS`` (1 hour). The link is built from
``PUBLIC_BASE_URL`` (never from the request's ``Host``), the token holds a
fingerprint of the current password so it works once, and the answer does not
reveal whether the address exists. A reset does **not** bypass two-factor
authentication.

Hosts and proxies
-----------------

Set ``PUBLIC_BASE_URL``. mcprack then accepts only that host (add more with
``TRUSTED_HOSTS``), and answers an unknown ``Host`` with a plain ``400``.
gunicorn listens on ``127.0.0.1`` and mcprack trusts exactly **one** proxy hop for
``X-Forwarded-For/-Proto/-Host/-Prefix``; the sample vhost removes any such header
a client sends. A forwarded prefix that is not a plain path (``//evil.example``)
is dropped.
