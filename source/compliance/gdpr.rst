Soulad s GDPR
=============

Tato kapitola vám pomůže provozovat mcprack v souladu s obecným nařízením
o ochraně osobních údajů (EU) 2016/679. Uvádí, jaké osobní údaje mcprack ukládá,
jak dlouho je uchovává a jak vyřídíte žádosti subjektů údajů. Nejde o právní
poradenství.

Přehled
-------

mcprack uchovává málo osobních údajů a je navržen tak, abyste je dokázali doložit:

- **Minimalizace údajů** — neukládá těla požadavků, argumenty nástrojů, odpovědi
  ani konverzace z chatu; jen kdo co udělal, kdy a odkud.
- **Ochrana soukromí ve výchozím nastavení** — žádná analytika ani sledovací
  cookies, telemetrie vypnutá, dokud ji nenastavíte, webový chat lze omezit pro
  každého uživatele.
- **Doba uchování pod vaší kontrolou** — nastavitelná doba uchování auditního
  záznamu a archivační příkaz, který před smazáním exportuje.
- **Práva subjektů údajů** — nástroje v CLI a webu pro zobrazení, opravu, omezení
  a smazání účtu a jeho údajů.
- **Zabezpečení zpracování** — dvoufázové ověření, šifrované přihlašovací údaje
  a auditní záznam odolný proti manipulaci (čl. 32).

Role
----

Vy, organizace provozující instanci mcprack, jste **správcem** osobních údajů
v ní. mcprack je software, který provozujete na vlastním serveru; projekt
z vaší instalace žádná data nedostává. Pokud instanci za vás hostuje třetí strana,
je vaším **zpracovatelem** a potřebujete s ní smlouvu o zpracování osobních údajů.

MCP servery, které zaregistrujete (ERP, pošta, monitoring, …), zpracovávají data
samy za sebe. mcprack jim jen předává požadavky; neukládá těla požadavků,
argumenty nástrojů ani odpovědi. Tyto systémy zahrňte do vlastních záznamů
o činnostech zpracování.

Osobní údaje, které mcprack ukládá
----------------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Kde
     - Údaje
     - Poznámka
   * - Uživatelský účet
     - Uživatelské jméno, e-mail, jméno a příjmení, typ účtu (lokální nebo LDAP),
       příznak administrátora, čas vytvoření
     - Účty LDAP přebírají jméno a e-mail z adresáře při každém přihlášení
   * - Přihlašovací tajemství
     - Hash hesla (jen lokální účty), tajemství TOTP, hashované záložní kódy
     - Po nastavení se už nikdy nezobrazí (:doc:`../security/two-factor`)
   * - API a OAuth tokeny
     - Hash tokenu, prefix, název, rozsahy, čas vytvoření, posledního použití
       a vypršení
     - Samotný token se zobrazí jen jednou a neukládá se
       (:doc:`../concepts/relay-and-tokens`)
   * - Volba serverů
     - Odebírané servery, oprávnění, žádosti o přístup
     - :doc:`../concepts/access-control`
   * - Osobní přihlašovací údaje
     - Hodnoty, které si uživatel k serveru přepsal (například osobní API klíč)
     - Šifrovaně ve Vaultwardenu nebo v lokálním úložišti
       (:doc:`../concepts/credentials`)
   * - Auditní záznam
     - Čas, uživatel, server, akce, výsledek, krátká zpráva, zdrojová IP adresa,
       název hostitele, ID požadavku
     - Nikdy těla požadavků, argumenty nástrojů ani hodnoty přihlašovacích údajů
       (:doc:`../concepts/audit`)
   * - Schválení nástrojů v chatu
     - Uživatel, server, název nástroje, otisk definice nástroje, čas schválení
     - Uloží se, když uživatel ve webovém chatu zvolí **Spustit vždy**; platí
       ``CHAT_TOOL_APPROVAL_DAYS`` dní (výchozí ``90``); uživatel je odvolá
       v části **Vždy spouštěné nástroje** na stránce chatu
       (:doc:`../howto/web-chat`)
   * - Předvolby chatu
     - Název předvolby, vlastník, rozsah, vybrané servery, uživatelé, se kterými
       je sdílena
     - Vytváří je uživatel ve webovém chatu
   * - Omezení přihlášení
     - Počítadla neúspěšných pokusů pro účet a pro adresu
     - Klíče jsou klíčované hashe; jména ani adresy se neukládají
   * - Podepsané zrcadlo auditu
     - Tytéž auditní události v systémovém žurnálu
       a v ``/var/log/mcprack/audit.log``
     - Uchovává je journald a logrotate, mimo databázi
       (:doc:`../security/audit-mirror`)
   * - Logy webového serveru
     - Přístupový a chybový log Gunicornu v ``/var/log/mcprack/``, logy Apache:
       IP adresa klienta, čas, požadovaná URL
     - Denní rotace, uchovává se 14 souborů (``/etc/logrotate.d/mcprack``); Apache
       se řídí vlastním nastavením logrotate

mcprack nastavuje jen cookies relace a CSRF nutné pro přihlášení. Neobsahuje
žádnou analytiku ani sledování. Export OpenTelemetry je vypnutý, dokud nenastavíte
``OTEL_ENABLED`` a nenasměrujete jej na vlastní kolektor.

Webový chat a LLM
-----------------

Webový chat (:doc:`../howto/web-chat`) neukládá konverzace na serveru: prohlížeč
je drží v záložce (``sessionStorage``) a posílá je s každým požadavkem. Každý
požadavek, včetně výsledků nástrojů, které chat zavolal, jde na LLM na adrese
``RECOMMENDED_LLM_BASE_URL``. Výsledky nástrojů mohou obsahovat osobní údaje
z vašich backendových systémů.

- Pokud LLM provozujete sami, je součástí vašeho vlastního zpracování.
- Pokud ho provozuje někdo jiný, je tato strana vaším **zpracovatelem** (nebo
  příjemcem); potřebujete smlouvu o zpracování a mimo EHP i nástroj pro předání
  údajů.
- Chat vypnete pro všechny nastavením ``CHAT_ENABLED=false``, pro jednu osobu
  v **Admin → Users → Edit** (*Smí používat chat*).

Každé volání nástroje z chatu a každé schválení **Spustit vždy** zapíše auditní
záznam s názvem nástroje, nikdy s argumenty ani výsledkem.

Právní základ
-------------

U zaměstnanců a dodavatelů, kteří mcprack používají při práci, je obvyklým
základem pracovní či smluvní vztah a váš oprávněný zájem na zabezpečení přístupu
k firemním systémům (čl. 6 odst. 1 písm. b) a f)). Auditní záznam slouží
k zabezpečení zpracování (čl. 32). Vlastní posouzení zapište do záznamů
o činnostech zpracování (čl. 30).

Záznamy o činnostech zpracování
-------------------------------

Do záznamů o činnostech zpracování (čl. 30) popište mcprack jako jednu činnost
zpracování, například:

- **Účel** — udělování a kontrola přístupu zaměstnanců a jejich AI klientů k MCP
  serverům; bezpečnostní logování.
- **Kategorie subjektů údajů** — zaměstnanci a dodavatelé s účtem.
- **Kategorie údajů** — tabulka výše.
- **Příjemci** — administrátoři instance; provozovatel LLM, je-li zapnutý webový
  chat; vaše správa logů, pokud žurnál přeposíláte.
- **Doba uchování** — viz níže.
- **Technická a organizační opatření** — viz *Zabezpečení zpracování*.

MCP servery za mcprackem jsou samostatné činnosti zpracování s vlastními záznamy.

Doba uchování
-------------

- **Auditní záznam** — ``AUDIT_RETENTION_DAYS`` v ``/etc/mcprack/env`` (výchozí
  ``90``). Nic se nemaže automaticky; naplánujte archivační příkaz, například
  v cronu:

  .. code-block:: bash

     sudo mcprack audit-archive --dry-run
     sudo mcprack audit-archive --format json --output /srv/archive/audit.json

  Příkaz nejprve staré záznamy exportuje, pak je smaže a o svém běhu zapíše jeden
  auditní záznam. Dobu uchování stanovte i pro exportované archivy.

- **Zrcadlo auditu a logy webu** — dodávané pravidlo logrotate uchovává 14 denních
  souborů ``/var/log/mcprack/*.log``. Dobu uchování žurnálu (``MaxRetentionSec=``
  v ``journald.conf``) a počet ``rotate`` v ``/etc/logrotate.d/mcprack`` nastavte
  podle své politiky. ``audit-verify`` potřebuje zrcadlo po celou dobu, kdy
  databáze řádky drží, proto ho uchovávejte alespoň ``AUDIT_RETENTION_DAYS``.

- **Schválení nástrojů v chatu** — vyprší po ``CHAT_TOOL_APPROVAL_DAYS`` dnech;
  prošlé schválení se už nepoužije, řádek zůstane, dokud ho uživatel neodvolá
  nebo se účet nesmaže.

- **Účty a tokeny** — zůstávají, dokud je nesmažete. Účty lidí, kteří odešli,
  zakažte nebo smažte a API tokenům nastavte datum vypršení.

Žádosti subjektů údajů
----------------------

Právo na přístup (čl. 15)
   Zobrazte účet v **Admin → Users** a exportujte auditní záznamy dané osoby:

   .. code-block:: bash

      sudo mcprack user list
      curl -s -H "Authorization: Bearer $TOKEN" \
           "https://mcprack.example.com/api/v1/audit-log?user_id=42"

   Uživatel vidí své odběry, tokeny a konfiguraci přímo v portálu.

Právo na opravu (čl. 16)
   Lokální účet opravte v **Admin → Users → Edit**. U účtů LDAP opravte údaje
   v adresáři; mcprack je převezme při příštím přihlášení.

Právo na výmaz (čl. 17)
   Smažte účet:

   .. code-block:: bash

      sudo mcprack user delete alice --yes

   Příkaz zastaví MCP procesy uživatele a smaže účet včetně API a OAuth tokenů,
   odběrů, oprávnění, osobních přepsaných přihlašovacích údajů, schválení nástrojů
   v chatu a předvoleb chatu. Existující
   auditní záznamy zůstanou, ale jejich odkaz na uživatele se vyprázdní
   (``ON DELETE SET NULL``); zdrojová adresa a čas zůstanou, dokud záznam
   nevyprší. Jejich uchování po dobu retence se obvykle zdůvodňuje bezpečnostním
   logováním (čl. 17 odst. 3); uveďte to v informacích o zpracování. Podepsané
   zrcadlo drží své řádky, dokud je neodstraní journald a logrotate.

Právo na omezení zpracování (čl. 18)
   Zablokujte přihlášení bez mazání dat:

   .. code-block:: bash

      sudo mcprack user disable alice

Právo na přenositelnost (čl. 20)
   Předejte vygenerovanou konfiguraci klienta (``sudo mcprack user config
   download alice claude``) a export auditu. Jiný obsah vytvořený uživatelem
   mcprack neuchovává.

Zabezpečení zpracování
----------------------

mcprack podporuje čl. 32 dvoufaktorovým ověřením, omezením pokusů o přihlášení,
čerstvým opětovným ověřením u nebezpečných akcí, šifrovaným úložištěm
přihlašovacích údajů, politikou příkazů a URL a auditním záznamem, u kterého se
pozná manipulace. Než instanci vystavíte do internetu, projděte
:doc:`../security/internet-checklist`.

Porušení zabezpečení
--------------------

Pomocí auditního záznamu a ``mcprack audit-verify`` zjistíte, kterých účtů
a serverů se incident týkal; potom přístup odeberte:

.. code-block:: bash

   sudo mcprack audit-verify --strict
   sudo mcprack user revoke-tokens alice

Pokud to čl. 33 vyžaduje, ohlaste incident dozorovému úřadu (ÚOOÚ) do 72 hodin.
