Dvoufaktorové ověření
=====================

Každý účet — lokální i z LDAP — může přihlášení chránit jednorázovým časovým
kódem (TOTP, RFC 6238: FreeOTP, Aegis, Google Authenticator nebo jakákoli
ověřovací aplikace). **Administrátoři ho mít musí.**

Přihlášení
----------

Se zapnutým dvoufaktorovým ověřením má přihlášení dva kroky: heslo a potom
šestimístný kód (nebo jeden ze záložních kódů). Samotné správné heslo relaci
nevytvoří. Mezikrok trvá nejvýše ``MFA_PENDING_SECONDS`` (300) a zruší se, pokud
se mezitím účet změní.

- Kód funguje **jednou**: časový krok posledního přijatého kódu se atomicky
  zaznamená, takže stejný kód nelze v době jeho platnosti použít znovu.
- Špatné kódy se započítávají do stejného zablokování jako špatná hesla. Správné
  heslo *není* dokončené přihlášení, takže počítadla nenuluje — jinak by ten, kdo
  zná heslo, mohl kód hádat bez omezení.
- Záložní kódy jsou na jedno použití. Na velikosti písmen ani mezerách při
  zadávání nezáleží.

Nastavení
---------

Uživatelské menu → *Two-factor authentication* → *Set up*:

1. Potvrďte heslo.
2. Zobrazený klíč zadejte do ověřovací aplikace (časový, šest číslic), nebo
   importujte adresu ``otpauth://`` uvedenou pod ním. QR kód není k dispozici.
3. Zadejte kód, který aplikace ukazuje.
4. Uložte si **deset záložních kódů**, které se zobrazí jen jednou.

Dokud kód nepotvrdíte, nic se nezapne, takže nedokončené nastavení nikdy nikoho
nezablokuje. Zapnutím se ukončí *ostatní* relace účtu.

Vypnutí a nové záložní kódy
---------------------------

Obojí vyžaduje současné heslo **i** kód a zapisuje se do auditu. Administrátoři
ověření vypnout nemohou.

Povinné pro administrátory
--------------------------

``MFA_REQUIRED_FOR_ADMINS`` (výchozí ``true``). Administrátor bez druhého faktoru
je místo administrace přesměrován na stránku nastavení a administrátorské REST
API odpovídá jeho relaci v prohlížeči ``403`` s kódem ``mfa_required``. Nemůže
také vytvořit API token s přístupem k administrátorskému API (neomezený token
nebo scope začínající ``admin:``). Po již existujících API tokenech se kód
nevyžaduje. Veřejné demo je z pravidla vyňato.

Když uživatel přijde o zařízení i záložní kódy
----------------------------------------------

Administrátor faktor resetuje: *Admin → Users → Reset two-factor
authentication*, nebo ``POST /api/v1/admin/users/{id}/mfa-reset``. Zablokovaný
administrátor použije server:

.. code-block:: bash

   sudo mcprack user mfa-status alice
   sudo mcprack user mfa-reset alice

Reset ukončí relace uživatele a zapíše se do auditu (``mfa_change``).

Uložení
-------

Sdílené tajemství se šifruje hierarchií klíčů lokálního úložiště tajemství
(``SECRET_KEY`` a ``SECRET_KEY_FALLBACKS``). Záložní kódy se ukládají jen jako
hashe s klíčem. Volby: ``MFA_ISSUER`` (název zobrazený v aplikaci),
``MFA_PENDING_SECONDS``, ``MFA_RECOVERY_CODE_COUNT``.
