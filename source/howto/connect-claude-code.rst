Připojení Claude Code
=====================

Claude Code čte MCP servery ze tří úrovní: ``local`` (výchozí pro
``claude mcp add``, uloženo pro aktuální projekt), ``project`` (soubor
``.mcp.json`` v repozitáři) a ``user`` (všechny vaše projekty). mcprack pro něj
generuje samostatný formát ``claude-code``, který **neobsahuje žádné tajemství**.

Vygenerovaný soubor
-------------------

.. code-block:: json

   {
     "mcpServers": {
          "mcprack": {
         "type": "http",
             "url": "https://mcprack.example.com/proxy/mcp/aggregate",
         "headers": { "Authorization": "Bearer ${MCPRACK_TOKEN}" }
       }
     }
   }

URL je obyčejná cesta relé; přihlašovací údaj si Claude Code přečte z proměnné
prostředí ``MCPRACK_TOKEN`` (``${VAR}`` se rozvine v ``url`` i ``headers``).
Soubor tedy lze uložit do repozitáře jako ``.mcp.json``. Proměnná má vlastní
název záměrně: proměnné, které vypadají jako přihlašovací údaje, například
``ANTHROPIC_API_KEY`` nebo ``NPM_TOKEN``, čte Claude Code v hlavičkách
vzdáleného serveru jako prázdné.

Postup krok za krokem
---------------------

.. figure:: /_static/screenshots/tokens.png
   :alt: API tokeny
   :width: 100%

   API tokeny

1. **Vytvořte token** se scope ``proxy:access`` (uživatelské menu → API tokens,
   nebo ``POST /api/v1/tokens``). Pokud nezvolíte jinak, vyprší po 90 dnech.
2. **Vyexportujte ho** tam, kde se Claude Code spouští — profil shellu, direnv,
   správce tajemství; ne repozitář:

   .. code-block:: bash

      export MCPRACK_TOKEN=mcr_...

3. **Přidejte agregovaný server**, buď uložením staženého souboru jako
   ``.mcp.json`` (úroveň project; Claude Code se každého člověka jednou zeptá na
   schválení projektového serveru), nebo příkazem ze stránky *Konfigurace klienta*:

   .. code-block:: bash

        claude mcp add --transport http --scope user mcprack \
           https://mcprack.example.com/proxy/mcp/aggregate \
          --header "Authorization: Bearer $MCPRACK_TOKEN"

4. V Claude Code spusťte ``/mcp`` a uvidíte agregované připojení. Jeho nástroje,
   zdroje a prompty jsou rozlišeny jmennými prostory podle názvu MCP serveru.

Se zapnutým OAuth
-----------------

Při ``OAUTH_ENABLED=true`` vygenerovaný soubor **nemá** ``headers``: Claude Code
provede přihlášení sám (``/mcp`` → authenticate, nebo ``claude mcp login``).
Hlavičku si přesto můžete vyžádat pomocí ``?auth=token``. Viz
:doc:`enable-oauth`.

Ověřte dřív, než to zkusí uživatelé
-----------------------------------

.. code-block:: bash

   sudo mcprack user config verify alice claude-code

Viz :doc:`verify-config`.

Když server hlásí ``failed``
----------------------------

.. code-block:: bash

   MCPRACK_TOKEN=mcr_... mcprack-mcp-probe --bearer --tools \
       https://mcprack.example.com/proxy/mcp/8

Sonda ukáže, ve kterém kroku se spojení přeruší. Časté příčiny najdete
v :doc:`../reference/troubleshooting`.
