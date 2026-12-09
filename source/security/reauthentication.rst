Znovuautentizace pro nebezpečné akce
====================================

Relaci prohlížeče správce mohou ukradnout a ukradená relace již prošla heslem a druhou faktickou kontrolou. Proto akce, které spouští kód, změňují, kdo má přístup nebo přesouvají tajné informace, potřebují heslo - a kód, pro účet se dvoufaktora autentizací - znovu, pokud nebyla relace ověřena v posledních ``ADMIN_REAUTH_SECONDS`` (600). Přihlášení počítá.
Co se opakuje
registrování, upravování, smazání a automatické rozpoznávání serverů;
instalace a odinstalace balíčků;
vytváření a změna účtů uživatele (včetně toho, že se někomu udělí práva správce);

obnovení dvoufaktorové autentizace někoho;
------------------------------------------

- přesun tajného skladu mezi Vaultwarden a místním skladem;
- vytvoření API tokenu, který by dosahoval administrativní API.
- Vše, co jen čte, nebo odberí přístup (zrušení tokenů, zastavení proxy, šablony, přizpůsobení pro uživatele), zůstane na jeden klik.
- Jak to vypadá
- V grafickém rozhraní přesměruje akce na *Potvrďte svou identitu* a zpět; formulář, kterého jste naplnili, se neuloží, takže ho musíte opět odeslat. Přes rozhraní REST API odpovídá ``403`` s kódem ``reauth_required``:
- Odpověď ``{"data": {"fresh_for": 600}}`` je platná tento počet sekund. Neplatné odpovědi jsou zdržovány a kontrolovány jako selhání přihlášení; špatný heslo nikdy nevyčerpá kód.

Co se nedotýká
**Tokeny BEARER** jsou vlastní přihlašovací údaje s omezenými právy a dobu platnosti.

Obvyční uživatelé a veřejné demonstrace.
----------------------------------------

``ADMIN_REAUTH_SECONDS=0`` vypne kontrolu. Relace z předchozí verze nemá časovací značku a bude požádána jednou.
Pro vývojáře
``mcprack/reauth.py`` zobrazuje chráněné koncové body (``SENSITIVE_ENDPOINTS``) a s důvodem každý jiný modifikující koncový bod administrátora. Test prochází mapou URL a selhá pro novou administrativní cestu, která je v žádném z seznamů, takže rozhodnutí se nemůže vynechat. Koncový bod, který vydává dlouhodobé přihlašovací údaje, musí také rozhodovat v pohledu (``CHECKED_IN_THE_VIEW``): jinak ukradená relace by mohla si sama vydat token.

.. code-block:: bash

   curl -b cookies -H "X-CSRFToken: $CSRF" -H 'Content-Type: application/json' \
        -d '{"password": "...", "code": "123456"}' \
        https://mcprack.example.com/api/v1/auth/reauth

The response ``{"data": {"fresh_for": 600}}`` is valid for that many seconds.
Wrong answers are throttled and audited like sign-in failures; a wrong password
never uses up a code.

What it does not affect
-----------------------

- **Bearer tokens** are credentials of their own, with scopes and an expiry.
- Ordinary users, and the public demo.

``ADMIN_REAUTH_SECONDS=0`` switches the check off. A session from before the
upgrade has no timestamp and is asked once.

For developers
--------------

``mcprack/reauth.py`` lists the guarded endpoints (``SENSITIVE_ENDPOINTS``) and,
with a reason, every other mutating admin endpoint. A test walks the URL map and
fails for a new admin route that is in neither list, so the decision cannot be
skipped. An endpoint that issues a long-lived credential must also decide in its
view (``CHECKED_IN_THE_VIEW``): otherwise a stolen session could simply mint itself
a token.
