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

Nejde o synchronizační nástroj: sama konfiguraci AI klienta nemění. Nestaví ani
na :doc:`mcprack-client`, čte ale stejné soubory ``client.env``.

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
uživatele, ne však obrazovku *API tokeny* v aplikaci ani správu.

Se starším mcprackem, nebo když potřebujete ``tokens:manage`` či ``admin:*``,
vytvořte token na serveru mcprack:

.. code-block:: bash

   sudo mcprack user token create alice --name tui@laptop \
       --scope profile:read --scope servers:read --scope selections:manage \
       --scope overrides:manage --scope config:read --scope llm:access \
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
   Modely, které smíte používat, a vaše spotřeba po měsících.

*Správa*
   Servery, uživatelé s oprávněními a odběry, žádosti o přístup, šablony,
   soukromé instance všech uživatelů, LLM modely, backendy a spotřeba a auditní
   záznam.

*MCPrack → Stav* ukazuje zdraví instance, váš účet a vaše MCP servery. Jazyk
změníte v nabídce *Nápověda*.

Chat, instalaci a testování serverů, nastavení dvoufaktorového ověření, trénovací
data a prostředí a tajemství serveru najdete ve webovém rozhraní.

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
     - Filtrovat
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
- Nový API token se zobrazí jen jednou. Ukládané soubory mají práva ``0600``.

.. warning::

   Token s přístupem k administrátorskému API je přihlašovací údaj mimo druhý
   faktor (viz :doc:`../concepts/relay-and-tokens`). Dejte mu krátkou platnost
   a zrušte ho, jakmile ho nepotřebujete.
