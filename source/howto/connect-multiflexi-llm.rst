Připojení agenta MultiFlexi LLM
===============================

Balíček ``multiflexi-llm`` obsahuje aplikaci **MCPRack LLM Agent**. Ta spouští
jazykový model jako úlohu MultiFlexi a nechá ho volat nástroje MCP přes
agregovanou adresu mcprack. Úloha tak může zpracovat zadání, které potřebuje
data z vašich serverů MCP, například „Vypiš problémy v Zabbixu starší než den“.

Agent používá jen agregovanou adresu. Nikdy se nepřipojuje přímo k backendům,
nepoužívá jejich přihlašovací údaje a nespouští lokální servery přes stdio.
Úplný popis aplikace najdete v anglické dokumentaci MultiFlexi v kapitole
*OpenAI-Compatible LLM Integration*.

Příprava v mcprack
------------------

#. Založte pro úlohy samostatný účet s co nejmenšími oprávněními
   (:doc:`grant-access`).
#. Vyberte účtu jen ty servery, které má agent používat.
#. Rozhodněte, jak se agent bude přihlašovat (viz další oddíl).

Volba agregované adresy
-----------------------

Mcprack zobrazuje jednu agregovanou adresu pro všechny vybrané servery účtu.
Podle nastavení má jeden ze dvou tvarů. Agent přijímá oba:

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Adresa z mcprack
     - Nastavení agenta
   * - ``https://mcprack.example.com/proxy/mcp/aggregate/<podepsaný-token>``
       (výchozí, když je OAuth vypnutý)
     - ``MCPRACK_BASE_URL`` nastavte na ``https://mcprack.example.com`` a
       ``MCPRACK_MCP_URL`` na celou adresu. ``MCPRACK_TOKEN`` může zůstat
       prázdný, protože požadavek ověřuje podepsaná cesta.
   * - ``https://mcprack.example.com/proxy/mcp/aggregate``
       (zapnutý OAuth nebo přístup s tokenem Bearer)
     - ``MCPRACK_BASE_URL`` nastavte na ``https://mcprack.example.com`` a
       ``MCPRACK_TOKEN`` na token API s oprávněním ``proxy:access`` nebo na
       přístupový token OAuth. ``MCPRACK_MCP_URL`` nechte prázdný.

Agent přijme ``MCPRACK_MCP_URL`` jen ve tvaru ``MCPRACK_BASE_URL``, za kterým
následuje ``/proxy/mcp/aggregate`` a nejvýše jeden segment s tokenem. Jinou
adresu odmítne, aby token nikdy neposlal na cizí server. ``MCPRACK_BASE_URL``
proto musí odpovídat adrese, kterou mcprack používá ve vygenerovaných URL
(``PUBLIC_BASE_URL``, viz :doc:`../reference/configuration`), včetně případné
cesty.

Podepsaný token v adrese přestane platit, když jeho stáří omezíte proměnnou
``PROXY_TOKEN_MAX_AGE_SECONDS`` nebo když účtu zneplatníte tokeny
(:doc:`../concepts/relay-and-tokens`). Šablona úlohy s takovou adresou pak
selhává, dokud do ní nevložíte novou. Pro pravidelně plánované úlohy proto
dejte přednost tokenu API.

Agent vyžaduje HTTPS nebo adresu ``localhost``. Pro důvěryhodnou neveřejnou
instalaci přes HTTP nastavte ``MCPRACK_ALLOW_INSECURE=1``.

Model doporučený mcprackem
--------------------------

Při ``MCPRACK_USE_RECOMMENDED_LLM=1`` si agent načte jazykový model z
``GET /api/v1/me/agent``. K tomu vždy potřebuje ``MCPRACK_TOKEN`` s oprávněním
``config:read``, a to i tehdy, když používáte podepsanou adresu. Token OAuth
potřebuje oprávnění ``mcp`` a ``mcprack:read``.

Povolené nástroje
-----------------

Do ``MCPRACK_ALLOWED_TOOLS`` zapište pole JSON s přesnými názvy nástrojů tak,
jak je vypisuje agregovaná adresa, včetně předpony serveru, kterou mcprack
přiděluje. Zástupné znaky nejsou podporované. Povolit můžete nejvýše 128
nástrojů a každý název musí mít 1 až 64 znaků z písmen, číslic, ``_`` a ``-``.
Nástroj, jehož název s předponou je delší než 64 znaků, povolit nelze.

.. warning::

   Uvedení nástroje v seznamu znamená, že ho agent smí spustit bez dohledu.
   Seznam není důkazem, že nástroj jen čte. Zkontrolujte každý nástroj a
   omezte oprávnění účtu v mcprack.

``MCPRACK_MAX_TOOL_CALLS`` omezuje počet volání nástrojů na jednu úlohu
(výchozí 8, nejvýše 64). Argumenty i výsledky jednotlivých volání jsou omezené
na 64 KiB. Jazykový model musí podporovat volání nástrojů podle rozhraní
OpenAI (``tools``).

Pokud po odeslání nástroje dojde k přechodné chybě, úloha skončí kódem 65
místo 75. MultiFlexi ji tak automaticky nezopakuje, protože nástroj už mohl
změnit data.

Příklad
-------

Spuštění zadání bez vstupního souboru s podepsanou agregovanou adresou.
Nahraďte ukázkové adresy a název nástroje vlastními hodnotami:

.. code-block:: bash

   mkdir -m 700 -p build/agent
   export MCPRACK_BASE_URL=https://mcprack.example.com
   : "${MCPRACK_MCP_URL:?Nejdřív načtěte podepsanou agregovanou adresu}"
   export MCPRACK_TOKEN=''
   export MCPRACK_ALLOWED_TOOLS='["catalog__lookup"]'
   export LLM_BASE_URL=https://llm.example.com/v1
   export LLM_PROMPT='Vyhledej povolený testovací záznam a shrň ho.'
   export OUTPUT_FILE="$PWD/build/agent/llm-output.txt"
   export RESULT_FILE="$PWD/build/agent/llm-report.json"
   multiflexi-llm --mcprack

Podepsaná adresa je přihlašovací údaj. Neukládejte ji do repozitáře ani do
sdílených skriptů.
