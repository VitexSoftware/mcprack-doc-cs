Auditní záznam
==============

mcprack zaznamenává události významné pro bezpečnost: přihlášení a jejich
selhání, stažení konfigurací, přístup k přihlašovacím údajům, spuštění a
zastavení proxy, zásahy administrátora, změny hesla a dvoufaktorového ověření,
souhlasy OAuth a vydání tokenů.

Záznam obsahuje čas (UTC), jednajícího uživatele, server, akci a její výsledek,
krátkou zprávu, zdrojovou adresu a identifikátor požadavku, který spojuje
události jednoho požadavku. **Těla požadavků, argumenty nástrojů ani hodnoty
přihlašovacích údajů se nezapisují nikdy.**

Registrací nebo úpravou serveru se určuje, co bude spouštět systémový uživatel
služby, proto tyto záznamy uvádějí, co se změnilo: starý a nový **příkaz**,
**hostitele z URL** (cestu jen jako otisk — URL webhooků mívají v cestě
tajemství), počet **argumentů s otiskem ``sha256``** (nikdy argumenty samotné,
ty někdy nesou token) a **názvy** přidaných a odebraných klíčů prostředí.

Prohlížení a uchovávání
-----------------------

Administrátoři záznam procházejí v **Admin → Audit Log** nebo přes
``GET /api/v1/audit-log``. Dobu uchování určuje ``AUDIT_RETENTION_DAYS`` (výchozí
90); nic se nemaže automaticky. Export a promazání starých záznamů:

.. code-block:: bash

   sudo mcprack audit-archive --dry-run
   sudo mcprack audit-archive                  # JSON, pak smaže
   sudo mcprack audit-archive --format csv --output /srv/archive/audit.csv

Odhalení manipulace
-------------------

Do tabulky se podle konvence jen přidává. Aby byly vidět změny provedené někým
s přístupem k databázi, zapisuje se každá událost navíc s ověřovacím podpisem
mimo databázi (:doc:`../security/audit-mirror`).
