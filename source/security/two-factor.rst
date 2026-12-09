Ochrana dvoufaktorová
=====================

Každé účetě - lokální nebo LDAP - může ochránit své přihlašování kódem časové jednorázové ověřování (TOTP, RFC 6238: FreeOTP, Aegis, Google Authenticator nebo jakýkoliv ověřovací aplikace). **Správci musí to mít.**
Přihlášení
Pokud je dvoufaktorová ochrana zapnutá, přihlášení má dva kroky: heslo, poté šestidigitový kód (nebo jeden z kódů pro zotavení). Správné heslo se bez ohledu na to nezahajuje sezenzí. Mezi nimi trvá ``MFA_PENDING_SECONDS`` (300) sekund a je zrušeno, pokud se účet změní.

Kód se používá jednou: časový krok posledního přijatého kódu je zaznamenán atomicky, takže stejný kód se nepodaří zopakovat během jeho platnosti.
-------------------------------------------------------------------------------------------------------------------------------------------------

Neplatné kódy se počítají jako stejně jako neplatné hesla. Správné heslo *nebož* dokončené přihlášení, takže jeho zobrazení nevymaže počítadla – jinak by kdo ví celé heslo mohl zkoušet kód bez omezení.
Kódy pro zotavení jsou jednorázové. Jejich zadání nebo zvolení se vždy podaří.
Nastavení
Nabídka uživatele → *Dvojfaktorová ochrana* → *Nastavení*:

- A code works **once**: the time step of the last accepted code is recorded
  atomically, so the same code cannot be replayed within its validity.
- Wrong codes count toward the same lock-out as wrong passwords. A correct
  password is *not* a finished sign-in, so it does not clear the counters —
  otherwise whoever knows the password could guess the code without limit.
- Zrušení, nové kódy pro zotavení

Oba kroky potřebují aktuální heslo **a** kód a jsou auditovány. Správci nemohou to zrušit.
------------------------------------------------------------------------------------------

Povinné pro správců

1. Confirm your password.
2. Enter the displayed key into your authenticator app (time-based, six digits),
   or import the ``otpauth://`` address shown below it. There is no QR code.
3. Zrušení končí sezenzím uživatele a je auditováno (``mfa_change``).
4. Uložení

Společný klíč je šifrovaný pomocí hierarchie klíčů lokálního úložiště tajných klíčů (``SECRET_KEY`` a ``SECRET_KEY_FALLBACKS``). Kódy pro zotavení jsou uloženy pouze jako hashe s klíčem. Volby: ``MFA_ISSUER`` (jméno zobrazené v aplikaci), ``MFA_PENDING_SECONDS``, ``MFA_RECOVERY_CODE_COUNT``.
locks anybody out. Switching it on ends the account's *other* sessions.

Turning it off, new recovery codes
----------------------------------

Both need the current password **and** a code, and are audited. Administrators
cannot turn it off.

Required for administrators
---------------------------

``MFA_REQUIRED_FOR_ADMINS`` (default ``true``). An administrator without a second
factor is sent to the set-up page instead of the admin area, and the admin REST API
answers ``403`` with the code ``mfa_required`` to their browser session. They also
cannot create an API token that reaches the admin API (an unrestricted token, or a
scope starting ``admin:``). API tokens that already exist are not asked for a
code. The public demo is exempt.

If a user loses the device and the recovery codes
-------------------------------------------------

An administrator resets the factor: *Admin → Users → Reset two-factor
authentication*, or ``POST /api/v1/admin/users/{id}/mfa-reset``. A locked-out
administrator uses the server:

.. code-block:: bash

   sudo mcprack user mfa-status alice
   sudo mcprack user mfa-reset alice

A reset ends the user's sessions and is audited (``mfa_change``).

Storage
-------

The shared secret is encrypted with the key hierarchy of the local secret store
(``SECRET_KEY`` and ``SECRET_KEY_FALLBACKS``). Recovery codes are stored only as
keyed hashes. Options: ``MFA_ISSUER`` (the name shown in the app),
``MFA_PENDING_SECONDS``, ``MFA_RECOVERY_CODE_COUNT``.
