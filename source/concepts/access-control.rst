Řízení přístupu
===============

Servery, oprávnění a výběry
---------------------------

O tom, co uživatel vidí, rozhodují tři nezávislé věci:

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Pojem
     - Význam
   * - Zapnutí
     - Přepínač serveru na úrovni administrátora. Vypnutý server nelze vybrat ani
       oslovit; jeho informační karta zůstává přihlášeným uživatelům viditelná.
   * - Oprávnění
     - Zda uživatel server *smí* používat (povolující nebo zakazující záznam pro
       dvojici uživatel a server).
   * - Výběr
     - Servery, které si uživatel *zvolil* do svého agregovaného endpointu.

Při ``STRICT_SERVER_PERMISSIONS=true`` (výchozí) nemá uživatel bez záznamů
o oprávnění žádný použitelný server: přístup musí být udělen výslovně. Karty
serverů si přesto může prohlížet a o oprávnění požádat. Je to důležité proto, že
účet z LDAP vzniká při prvním přihlášení komukoli, koho adresář ověří. Na
``false`` to nastavte jen v důvěryhodné síti, kde smí všichni používat všechno.

Nové servery
------------

Server, který administrátor založí nebo nainstaluje (administrace, REST API,
``mcprack server create``), mají rovnou povolený všichni v tu chvíli existující
uživatelé, takže jde hned používat. Do odběrů si ho každý přidá sám. Omezit ho
lze zákazem u konkrétního uživatele; aktualizace serveru oprávnění nemění.
Účty založené později dostávají přístup jako dosud.

Žádost o přístup
----------------

Uživatel, který nesmí používat zapnutý server, o něj může požádat z jeho karty.
Čekající žádosti administrátor vyřizuje v *Admin → Access Requests*. Schválením
se udělí oprávnění, ale server se uživateli nepřidá do odběrů; vybere si ho sám
na stránce *MCP servers*. Zamítnutou žádost lze později podat znovu.

Šablony
-------

*Konfigurační šablona* sdružuje oprávnění a předvybrané servery (například „tým
podpory“). Použitím šablony se oprávnění a výběr uživatele nahradí obsahem
šablony; individuálně přepsané přihlašovací údaje zůstanou. Šablona není živá
vazba — její úprava nezmění uživatele, na které už byla použita.

.. code-block:: bash

   sudo mcprack template create support --label "Support team"
   sudo mcprack template set-servers support --allow zabbix --allow redmine --select zabbix
   sudo mcprack template apply support alice

Vlastní hodnoty uživatele
-------------------------

Server může uživatelům dovolit přepsat jednotlivé hodnoty prostředí (například
osobní API token). Sdílené přihlašovací údaje chrání tato pravidla:

- Uživatel smí nastavit jen názvy, které server deklaruje, a dále názvy
  vypadající jako přihlašovací údaj — takové, jejichž poslední slovo je
  ``TOKEN``, ``SECRET``, ``PASSWORD``, ``KEY``, ``PAT``, ``AUTH``, ``COOKIE`` a
  podobně. Názvy, které mění chování procesu (``PATH``, ``LD_*``,
  ``NODE_OPTIONS``, ``PYTHON*``, nastavení proxy a CA ...), se odmítají vždy.
  ``OVERRIDE_UNDECLARED_KEYS=any`` povolí i jiné libovolné názvy; seznam
  zakázaných platí dál.
- Pokud uživatel přesměruje hodnotu určující *endpoint* (název končící na
  ``_URL``, ``_HOST``, ``_INSTANCE``, ``_ENDPOINT``), sdílená tajemství
  administrátora se s ní **nepředají**: použijí se jen vlastní údaje uživatele.

Administrátoři
--------------

Administrátoři mohou používat administraci a administrátorské REST API.
Potřebují druhý faktor (:doc:`../security/two-factor`) a před nejrizikovějšími
akcemi musí znovu potvrdit heslo (:doc:`../security/reauthentication`).

V katalogu MCP smí administrátor používat každý **zapnutý** server i bez
výslovného povolení — jinak by server zaregistrovaný po sepsání jeho oprávnění
byl nedostupný, protože administrátor nemůže podávat žádosti o přístup. Výslovný
**zákaz** má přesto přednost. Pro ostatní uživatele platí pravidla uvedená výše.
