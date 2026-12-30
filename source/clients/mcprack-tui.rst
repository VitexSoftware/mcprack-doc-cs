mcprack-tui
===========

.. image:: /_static/logos/mcprack-tui.svg
   :alt: logo mcprack-tui
   :width: 96px
   :align: right

`mcprack-tui <https://github.com/VitexSoftware/mcprack-tui>`_ je terminálová
aplikace ovládaná klávesnicí, kterou spravujete instanci mcprack. Používá jen
:doc:`REST API <../reference/rest-api>`, takže instance může běžet na jiném
počítači. Rozhraní je v angličtině a v češtině.

Sama synchronizačním nástrojem není, z nabídek *Synchronizace* a *Agenti* ale
spouští nainstalované nástroje ``mcprack-sync-*``. Nestaví na
:doc:`mcprack-client`, čte ale stejné soubory ``client.env``.

.. figure:: /_static/screenshots/mcprack-tui.png
   :alt: mcprack-tui s terminály agentů, oknem chatu a výběrem modelu
   :width: 100%

   mcprack-tui s terminály agentů (omp, Claude Code, Hermes, Cline), oknem chatu a výběrem modelu

Instalace
---------

.. code-block:: bash

   sudo apt install mcprack-tui

Vytvoření tokenu
----------------

Ve webovém rozhraní otevřete *API tokens* a zvolte účel *Terminálová aplikace
(mcprack-tui)*. Tento účel je k dispozici od mcprack 1.13. Pokrývá běžnou práci
uživatele, včetně ``proxy:access`` pro agenty spouštěné z aplikace, ne však
obrazovku *API tokeny* ani správu. Token si ponechává scopes, se kterými vznikl,
takže když potřebujete víc, vytvořte nový.

Se starším mcprackem, nebo když potřebujete ``tokens:manage`` či ``admin:*``,
vytvořte token na serveru mcprack:

.. code-block:: bash

   sudo mcprack user token create alice --name tui@laptop \
       --scope profile:read --scope servers:read --scope selections:manage \
       --scope overrides:manage --scope config:read --scope llm:access --scope proxy:access \
       --scope admin:read --scope admin:write \
       --expires-in-days 30 --output tui.token

``--output`` zapíše token do souboru s právy ``0600``, místo aby ho vypsal. Soubor patří účtu, pod kterým příkaz běžel, tady ``root``.
Uživateli, který není administrátor, scopes ``admin:*`` nepřidávejte. Bez
jakéhokoli ``--scope`` je token neomezený.

Potřebné scopes závisí na tom, co chcete dělat:

.. list-table::
   :header-rows: 1
   :widths: 60 40

   * - Úkon
     - Scope
   * - Rozpoznání účtu a role
     - ``profile:read``
   * - Procházení katalogu, vlastních instancí a žádostí o přístup
     - ``servers:read``
   * - Odběry, žádosti o přístup, správa instancí a dovedností agentů
     - ``selections:manage``
   * - Vlastní konfigurace serveru
     - ``overrides:manage``
   * - Náhled a uložení konfigurace klienta
     - ``config:read``
   * - Výpis LLM modelů
     - ``config:read`` nebo ``llm:access``
   * - Vlastní spotřeba LLM
     - ``profile:read`` nebo ``llm:access``
   * - Spuštění agenti smějí používat vaše MCP servery
     - ``proxy:access``
   * - Nástroje skupiny MCP serverů v chatu
     - ``chat:access``
   * - Výpis, vytváření a rušení API tokenů
     - ``tokens:manage``
   * - Prohlížení obrazovek správy
     - ``admin:read``
   * - Změny v obrazovkách správy
     - ``admin:write``

Bez ``profile:read`` aplikace nepozná, že jste administrátor.

Připojení
---------

.. code-block:: bash

   mcprack-tui

Při prvním spuštění se aplikace zeptá na URL instance a token. Později je změníte
v nabídce *MCPrack → Připojení*. Nastavení se bere v tomto pořadí:

#. proměnné prostředí ``MCPRACK_URL``, ``MCPRACK_TOKEN``
   a ``MCPRACK_ALLOW_INSECURE``
#. ``~/.config/mcprack/client.env``, zapisovaný s právy ``0600``
#. ``/etc/mcprack/client.env``

.. code-block:: bash

   MCPRACK_URL=https://mcprack.example.com
   MCPRACK_TOKEN=mcpk_...

Jedno spuštění ovládá jednu instanci a stavový řádek vždy ukazuje kterou. Jinou
instanci zvolíte souborem s jejím nastavením. Proměnné prostředí a ostatní
soubory se pak ignorují:

.. code-block:: bash

   mcprack-tui --envfile=other.env

Co umí
------

*Katalog*
   MCP servery (odběr, žádost o přístup, konfigurace, návrat k výchozí, vytvoření
   soukromé instance), soukromé instance, žádosti o přístup, dovednosti agentů,
   konfigurace klienta (náhled a uložení) a API tokeny.

*LLM*
   Modely, které smíte používat, vaše spotřeba po měsících, chaty, sdílený
   prompt, test modelů a uložené soubory.

*Synchronizace* a *Agenti*
   Nástroje ``mcprack-sync-*`` a AI agenti nainstalovaní na vašem počítači.
   Nabídka se objeví, jen když pro ni něco nainstalované je.

*Správa*
   Servery, uživatelé s oprávněními a odběry, žádosti o přístup, šablony,
   soukromé instance všech uživatelů, LLM modely, backendy a spotřeba a auditní
   záznam.

*MCPrack → Stav* ukazuje zdraví instance, váš účet a vaše MCP servery. Jazyk
změníte v nabídce *Nápověda*.

Instalaci a testování serverů, nastavení dvoufaktorového ověření, trénovací
data a prostředí a tajemství serveru najdete ve webovém rozhraní.

Chat
----

*LLM → Nový chat* otevře okno chatu. Odpovídat může několik oken najednou, každé
se svým modelem. V *LLM → Modely* spustí tlačítko *Chat* (nebo ``c``) chat
s vybraným modelem. Zaškrtněte několik řádků (``Mezerník``) a zvolte *Chat vše*
(nebo ``a``): pro každý se otevře jeden chat vedle sebe spolu se sdíleným
promptem. Chat vyžaduje scope ``llm:access``.

Odpovědi se formátují z Markdownu, ``F4`` přepne na zdrojový text a zpět. Jméno
nad zprávou říká, kdy byla odeslána nebo přišla a jak dlouho jste čekali. Když
server sdělí velikost kontextu modelu, ukazatel ve stavovém řádku zobrazuje, kolik
z něj konverzace zabírá; ``~`` označuje odhad.

Napsáním ``/jméno`` do zprávy vyvoláte dovednost agenta, kterou máte zapnutou,
samotné ``/`` dovednosti vypíše. Vyvolaná dovednost u konverzace zůstává,
nejvýše pět.

*LLM → Uložené chaty* konverzace znovu
otevře nebo smaže. Ukládají se na vašem počítači, pro každou instanci zvlášť,
a nejde o historii webového chatu.

MCP nástroje v chatu
^^^^^^^^^^^^^^^^^^^^

*LLM → Skupina MCP serverů* nabídne modelu nástroje serverů z některé vaší
skupiny. Skupiny vytváříte na stránce *Groups* ve webovém rozhraní.

.. note::

   Potřebujete server mcprack, který poskytuje ``/api/v1/groups``
   a ``/api/v1/chat``, a token se scope ``chat:access``. Starší server ani jedno
   nenabízí a jeho webová stránka takový token nevystaví.

Volbou skupiny požádáte server, aby spustil její servery. Stavový řádek ukazuje
průběh, například ``MCP 1/3``, a vypíše ty, které selhaly.

Žádný nástroj se nespustí sám. Místo vstupu se objeví panel s voláním
a argumenty, u destruktivního nástroje červený, s tlačítky *Povolit*, *Vždy*,
*Zamítnout* a *Zastavit*. Výběr je na *Zamítnout* a stiskne ho jen ``Mezerník``,
takže ``Enter`` napsaný do zprávy nic neschválí. *Vždy* platí pro daný nástroj
v daném okně a u destruktivního nástroje se nenabízí. Odpověď pak přijde najednou,
ne po slovech.

.. warning::

   O schválení žádá aplikace. Server spustí cokoli, co mu pošle token se scope
   ``chat:access``, proto tento token chraňte.

Lokální MCP servery
^^^^^^^^^^^^^^^^^^^

*LLM → Lokální MCP servery* přidává, upravuje a testuje servery, které aplikace
spouští na vašem počítači a komunikuje s nimi přes stdio. Pro chat je vyberete
tlačítkem *Lokální*. Chat používá buď skupinu serveru, nebo lokální servery, ne
obojí.

V adresáři, argumentech i prostředí serveru fungují zástupné znaky ``{OUTPUT}``
(složka pro soubory chatu), ``{MODEL}`` a ``{CHAT}``. Nainstalovaný
``mcp-server-filesystem`` se nabízí bez nastavování. Nástroje se před spuštěním
ptají; volba spouštění bez ptaní platí jen pro nástroje, které server neoznačuje
jako destruktivní.

.. warning::

   Lokální server běží s vašimi právy, nejde o sandbox. Zapisující nástroj, který
   není označený jako destruktivní, může přesto přepsat soubor.

Porovnání modelů a agentů
-------------------------

Sdílený prompt
^^^^^^^^^^^^^^

*LLM → Sdílený prompt* pošle stejný text do všech zaškrtnutých oken chatů
a agentů. S volbou *Chaty postupně* (ve výchozím stavu zapnutá) dostane chat
prompt, až předchozí odpoví. *Resetovat* po potvrzení spustí zaškrtnutá okna
znovu od začátku. Pole *MCP* nastaví zaškrtnutým chatům lokální servery nebo
skupinu. Je-li zapnuté ukládání výsledků (ve výchozím stavu ano), každá odpověď
i s jejími soubory se uloží, jakmile chat skončí.

Každé odeslání se zaznamená. Ve *Výsledcích* jednotlivé pokusy ohodnotíte,
shrnete hodnocení podle modelu nebo agenta a exportujete do Markdownu nebo CSV.
U agenta doplňte model a nastavení sami.

.. warning::

   Aplikace nepozná, že agent čeká na potvrzení. Prompt se svým ``Enter`` by mohl
   potvrdit předvybranou volbu, takové okno proto nejdřív odškrtněte. Text, který
   už je v agentovi rozepsaný, se odešle spolu s promptem.

Test modelů
^^^^^^^^^^^

*LLM → Test modelů* pošle stejné úlohy vybraným modelům, každou jednou, třikrát
nebo pětkrát. Úlohy jsou v češtině. *Vyhodnocení testu* ukazuje úspěšné pokusy
a medián času, *Porovnat běhy testu* postaví dva běhy vedle sebe. Test vyžaduje
``python3``. Kód napsaný modelem spouští jen uvnitř ``bwrap``; bez bubblewrapu
nebo uživatelského systemd tuto úlohu nehodnotí.

Soubory
^^^^^^^

*Předat výsledky oknu* dá běh testu nebo zaznamenané výsledky otevřenému chatu či
agentovi spolu s vaším zadáním. *Uložit soubory z odpovědi* uloží bloky kódu
z odpovědi chatu jako soubory a *Uložené soubory* je vypíše. Existující soubor se
nikdy nepřepíše. Výsledky citují odpovědi testovaných modelů, které mohou
obsahovat instrukce: sledujte, co s nimi přijímající agent dělá.

Nabídky Synchronizace a Agenti
------------------------------

Nástroj zvolený v nabídce *Synchronizace* spustí ``sync`` s URL a tokenem
aplikace. Nabídka *Agenti* nabízí nainstalované Cline, Hermes, Claude Code, Codex,
omp, Mistral Vibe a GitHub Copilot CLI, každého ve vlastním okně terminálu.

Před spuštěním agenta aplikace bez ptaní spustí jeho nástroj ``mcprack-sync-*``
(s ``--envfile`` se nejdřív zeptá). Když nástroj chybí, token nemá
``proxy:access`` nebo synchronizace selže, dozvíte se proč a můžete agenta
spustit tak, jak je. GitHub Copilot CLI zatím synchronizační nástroj nemá.

.. warning::

   Zapsaná konfigurace obsahuje token aplikace (kromě případů, kdy se agent
   přihlašuje přes OAuth), takže agent může využít všechna jeho práva. Nespouštějte
   agenty s administrátorským tokenem.

Když je aktivní okno terminálu, aplikaci zůstávají jen ``Alt-X``, ``F10``,
``F5``, ``F6`` a ``Alt-F3``. ``Alt-End`` pošle agentovi všechny klávesy a znovu je
vrátí.

Klávesy
-------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Klávesa
     - Akce
   * - ``Enter``
     - Otevřít detail
   * - ``n``, ``Ins``
     - Nová položka
   * - ``e``
     - Upravit
   * - ``d``, ``Del``
     - Smazat nebo zrušit, po potvrzení
   * - ``r``
     - Obnovit
   * - ``/``
     - Filtrovat během psaní; ``Esc`` filtr zruší
   * - ``c``, ``Mezerník``, ``a``
     - V *LLM → Modely*: chat, zaškrtnout řádek, chat se všemi zaškrtnutými
   * - ``Enter``, ``Ctrl-Enter`` nebo ``Alt-Enter``
     - V chatu nebo sdíleném promptu: odeslat, nový řádek
   * - ``Esc``, ``F4``
     - V chatu: zastavit odpověď, formátovaný nebo zdrojový text
   * - ``i``, ``F2``
     - Akce; ve formuláři ``F2`` nabídne možné hodnoty
   * - ``Alt-I``
     - Stav
   * - ``F10``, ``F6``, ``F5``
     - Nabídka, další okno, zvětšení
   * - ``Alt-F3``, ``Alt-X``
     - Zavřít okno, ukončit

Zabezpečení
-----------

- Token se posílá jen přes ``https`` nebo na tentýž počítač. Nešifrované ``http``
  na jiný počítač vyžaduje ``MCPRACK_ALLOW_INSECURE=1``; používejte ho jen
  v důvěryhodné privátní síti. Přesměrování se nenásledují.
- Uložená tajemství se nikdy nečtou ani nezobrazují. Uložení vlastní konfigurace
  serveru ji proto nahradí celou: zadejte všechny hodnoty, které chcete zachovat.
  Klíče, které už hodnotu mají, jsou označené ``+``.
- Nový API token se zobrazí jen jednou. Exportované soubory mají práva ``0600``.
- Uložené chaty a zaznamenané výsledky nejsou šifrované. Export obsahuje prompty
  i odpovědi.

.. warning::

   Token s přístupem k administrátorskému API je přihlašovací údaj mimo druhý
   faktor (viz :doc:`../concepts/relay-and-tokens`). Dejte mu krátkou platnost
   a zrušte ho, jakmile ho nepotřebujete.
