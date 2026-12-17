Čerstvé ověření před nebezpečnými akcemi
========================================

Relaci administrátora v prohlížeči lze ukrást a ukradená relace už heslem i
druhým faktorem prošla. Proto akce, které spouštějí kód, mění, kdo má přístup,
nebo přesouvají tajemství, vyžadují heslo — a u účtu s dvoufaktorovým ověřením i
kód — **znovu**, pokud relace nebyla ověřena v posledních
``ADMIN_REAUTH_SECONDS`` (600). Přihlášení se počítá.

Co se ptá znovu
---------------

- registrace, úprava, mazání a autodetekce serverů;
- instalace a odinstalace balíčků;
- vytváření a úpravy uživatelských účtů (včetně povýšení na administrátora);
- reset dvoufaktorového ověření někoho jiného;
- přesun úložiště tajemství mezi Vaultwardenem a lokálním úložištěm;
- vytvoření API tokenu, který by dosáhl na administrátorské API.

Vše, co jen čte nebo přístup odebírá (zneplatnění tokenů, zastavení proxy,
šablony, hodnoty přepsané po uživatelích), zůstává na jedno kliknutí.

Jak to vypadá
-------------

Ve webovém rozhraní akce přesměruje na *Confirm your identity* a zpět;
rozepsaný formulář se neukládá, takže ho odešlete znovu. Přes REST API je
odpovědí ``403`` s kódem ``reauth_required``:

.. code-block:: bash

   curl -b cookies -H "X-CSRFToken: $CSRF" -H 'Content-Type: application/json' \
        -d '{"password": "...", "code": "123456"}' \
        https://mcprack.example.com/api/v1/auth/reauth

Odpověď ``{"data": {"fresh_for": 600}}`` platí uvedený počet sekund. Chybné
odpovědi se omezují a auditují stejně jako neúspěšná přihlášení; špatné heslo
nikdy nespotřebuje kód.

Čeho se to netýká
-----------------

- **Bearer tokeny** jsou samostatné přihlašovací údaje se scopes a dobou
  platnosti.
- Běžní uživatelé a veřejné demo.

``ADMIN_REAUTH_SECONDS=0`` kontrolu vypne. Relace z doby před aktualizací nemá
časové razítko a zeptá se jednou.

Pro vývojáře
------------

``mcprack/reauth.py`` uvádí chráněné endpointy (``SENSITIVE_ENDPOINTS``) a s
odůvodněním i všechny ostatní měnící administrátorské endpointy. Test prochází
mapu URL a selže pro novou administrátorskou cestu, která není v žádném ze
seznamů, takže rozhodnutí nelze přeskočit. Endpoint, který vydává dlouhodobý
přihlašovací údaj, musí rozhodnout také ve svém view
(``CHECKED_IN_THE_VIEW``): jinak by si ukradená relace prostě vyrobila token.
