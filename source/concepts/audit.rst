Kontrolní záznam
================

Aplikace mcprack zaznamenává události se bezpečnostním významem: přihlášení a neúspěchy, stahování konfigurací, přístup ke kredentálům, zahájení a ukončení proxysů, změny administrátorů, změny hesel a dvoufaktorových kódů, souhlasy s OAuth a vydávání tokenů.
Záznam obsahuje čas (UTC), aktivního uživatele, serveru, akci a její výsledek, krátký popis, zdrojovou adresu a identifikátor požadavku, který skupuje události jednoho požadavku. **Těla požadavků, nástrojových argumentů a hodnot kredentálů nikdy není zapisováno.**
Registrace nebo upravování serveru definuje, co provádí služební uživatel, takže tyto záznamy řeknou, co se změnilo: stará a nová **příkaz**, **adresa URL hostitele** (cesta pouze jako otisk – URL webhooků si udržují tajemství v cestě), počet **argumentů s otiskem SHA256** (nikdy se nikdy nikdy nikdy nikdy nevysílají, protože často obsahují token), a **jména** nově přidaných nebo odstraněných klíčů prostředí.

An entry holds the time (UTC), the acting user, the server, the action and its
result, a short message, the source address and a request id that groups the
events of one request. **Request bodies, tool arguments and credential values are
never written.**

sudo mcprack audit-archive --dry-run
sudo mcprack audit-archive                  # JSON, pak vymazat
sudo mcprack audit-archive --format csv --output /srv/archive/audit.csv
Záznam se potvrzením
Tabulka je konvenceí jen pro přidávání nových záznamů. Abychom zachytit změny někoho s přístupem ke databázi, každé události je také zapisováno vně databáze (viz :doc:`../security/audit-mirror`).

Viewing and retention
---------------------

Administrators browse the trail at **Admin → Audit Log** or through
``GET /api/v1/audit-log``. ``AUDIT_RETENTION_DAYS`` (default 90) is the retention
window; nothing is deleted automatically. Export and purge old entries:

.. code-block:: bash

   sudo mcprack audit-archive --dry-run
   sudo mcprack audit-archive                  # JSON, then delete
   sudo mcprack audit-archive --format csv --output /srv/archive/audit.csv

Tamper evidence
---------------

The table is append-only by convention. To make changes by somebody with database
access visible, every event is also written, authenticated, outside the database
(:doc:`../security/audit-mirror`).
