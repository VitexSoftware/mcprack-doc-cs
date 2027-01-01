Správa mcprack pomocí AI agenta
===============================

mcprack zpřístupňuje koncový bod MCP pro správu na ``/mcp/management``. Je-li
zapnuto ``OAUTH_ENABLED=true``, mcprack také zajistí vestavěnou položku katalogu
``mcprack-management``. Tato položka podléhá běžným oprávněním ACL a výběru
uživatele. Její nástroje se objeví v agregovaném připojení pouze tehdy, když je
položka povolena a uživatel ji vybere.

Agent se autentizuje jako uživatel mcprack a dostane jen nástroje odpovídající
jeho roli a rozsahům tokenu. Tento koncový bod nepřijímá cookies z prohlížeče.

Zapnutí OAuth
-------------

Nastavte veřejnou adresu HTTPS a zapněte vestavěný autorizační server:

.. code-block:: bash

   # /etc/mcprack/env
   OAUTH_ENABLED=true
   PUBLIC_BASE_URL=https://mcprack.example.com

Po změně soubor restartujte mcprack. Klient AI zjistí metadata chráněného zdroje
na adrese:

.. code-block:: text

   https://mcprack.example.com/.well-known/oauth-protected-resource/mcp/management

Přímá adresa řídicího koncového bodu je:

.. code-block:: text

   https://mcprack.example.com/mcp/management

Při zapnutí OAuth se v katalogu zobrazí vestavěná položka
``mcprack-management``. Nové účty ji mají připravenou k použití (viz níže);
ostatním musí v přísném režimu správce udělit oprávnění a uživatel ji musí
vybrat jako ostatní servery. Samostatná položka se nepřidává do každé
vygenerované konfigurace.

Každý nový účet včetně správců má tento server odebíraný a dostane soukromou
skupinu **MCPRack**, která ho obsahuje: agenta připojte na URL skupiny ze
stránky *Skupiny serverů*. Server, jehož odběr agent přihlásí, se na této URL
objeví, až ho agent také přidá do skupiny. Účtům založeným dříve skupinu přidá
``sudo mcprack user starter-group --all``; účet, kterému je server výslovně
zakázán, se přeskočí.

Požadované rozsahy
------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Rozsah
     - Dostupné nástroje
   * - ``mcprack:read``
     - Čtení profilu, katalogu, výběrů a generovaných konfigurací klienta
   * - ``mcprack:manage``
     - Navíc změna výběrů a osobní konfigurace serverů
   * - ``mcprack:admin:read``
     - Navíc čtení administrátorských dat, pokud je účet správcem
   * - ``mcprack:admin:write``
     - Navíc změny administrátorských dat, pokud je účet správcem

Rozsahy OAuth nezvyšují oprávnění účtu. Běžný uživatel nikdy nezíská
administrátorské nástroje jen proto, že je klient vyžádal.

Uživatelské nástroje
--------------------

Uživatel může požádat agenta, aby:

- vypsal katalog včetně stavu oprávnění, výběru a přepisů;
- vybral nebo zrušil výběr povoleného serveru MCP;
- požádal o přístup k odmítnutému serveru;
- zobrazil povolené konfigurační klíče serveru;
- nahradil nebo obnovil osobní konfiguraci serveru;
- vygeneroval konfiguraci pro AI klienta.

Čtení konfigurace vrací názvy klíčů a jejich označení jako tajné, nikoli hodnoty.
Nástroje nahrazující úplnou konfiguraci přebírají ``secret_keys``, aby již tajný
údaj nebyl omylem uložen jako prostý text. Nastavení se ověřuje proti zásadám
proměnných prostředí serveru.

Administrátorské nástroje
-------------------------

Správci dostanou podle rozsahů nástroje pro:

- registraci, změnu a odstranění serverů a jejich stav bez zápisu;
- vytvoření, změnu a odstranění uživatelů;
- oprávnění, výběry a konfiguraci jednotlivých uživatelů;
- schválení nebo zamítnutí žádostí o přístup;
- šablony konfigurace;
- zneplatnění tokenů a reset MFA;
- přístup k auditnímu logu.

Každá administrátorská operace prochází stejnými REST obsluhami jako webové
rozhraní. Proto stejně platí ACL, zásady koncových bodů a příkazů, omezení demo
režimu, úložiště tajných údajů a auditní záznamy.

Nástroje měnící účty, registrující příkazy nebo udělující oprávnění jsou označeny
jako destruktivní. Agenta instruujte, aby před jejich voláním žádal potvrzení.
Bearer token je samostatným přihlašovacím údajem a nevyžaduje nové heslo při
každém volání. Administrátorské tokeny mějte krátkodobé a udělte jim jen potřebné
rozsahy.

Osobní API token
----------------

Pro klienta bez podpory OAuth vytvořte časově omezený osobní API token s
požadovanými REST rozsahy a přidejte hlavičku ``Authorization: Bearer``.
Obvyklé uživatelské rozsahy jsou ``servers:read``, ``selections:manage``,
``overrides:manage`` a ``config:read``. Administrátorský token navíc potřebuje
``admin:read`` a/nebo ``admin:write``.

Token neukládejte do správy verzí. Upřednostněte OAuth a nikdy nevkládejte
neomezený administrátorský token do sdílené konfigurace projektu.

Řešení potíží
-------------

- ``401 invalid_token`` — hlavička chybí, token byl zneplatněn či vypršel, nebo
  neobsahuje rozsah pro správu.
- ``Administrator privileges are required`` — ověřený účet není správcem.
- ``The bearer token lacks the scope required for this tool`` — vytvořte nový
  token nebo potvrďte širší rozsah OAuth.
- Nástroj chybí v ``tools/list`` — koncový bod jej záměrně skryje mimo roli a
  rozsahy uživatele.
- Server ``mcprack-management`` chybí v agregátu — zkontrolujte jeho ACL a výběr.
- ``demo_mode`` — veřejné demo blokuje změny serverů, účtů a přihlašovacích
  údajů i přes řídicí koncový bod.
