mcprack-sync-cline (doporučený agent)
=====================================

.. image:: /_static/logos/cline.png
   :alt: cline logo
   :width: 96px
   :align: right

mcprack doporučuje svým uživatelům jako AI agenta open-source **Cline CLI**
(příkaz ``cline``, balíček ``cline-client``) s vlastním LLM.
``mcprack-sync-cline`` Cline nastaví jedním krokem: MCP servery, které jste si
v mcpracku vybrali, i LLM, které váš mcprack doporučuje. Postaveno na
:doc:`mcprack-client`.

Skupiny serverů
---------------

Do klienta se registrují jen skupiny serverů, které si vyberete, vždy jedna
položka ``mcprack-<skupina>`` za skupinu. Skupiny založíte na
``<mcprack>/groups``. Vyžaduje to ``mcprack-client`` 1.8.0 nebo novější
a aktuální mcprack.

.. code-block:: bash

   mcprack-sync-cline sync                 # zeptá se na skupiny a nechá si je potvrdit
   mcprack-sync-cline sync --group NAZEV   # bez dotazů; lze opakovat

Volba se pamatuje. Bezobslužné spuštění použije jen ji a samo žádnou skupinu
nepřidá; bez potvrzené volby nezmění nic. Po synchronizaci v terminálu vám
nástroj nabídne hodinový uživatelský časovač systemd.

Instalace a nastavení
---------------------

V mcpracku si vytvořte osobní API token (uživatelské menu → API tokeny) se
scope ``config:read`` — a ``proxy:access``, pokud instance běží s OAuth.

.. code-block:: bash

   sudo apt install cline-client mcprack-sync-cline
   mcprack-sync-cline configure --url https://mcprack.example.com   # zeptá se na token
   mcprack-sync-cline sync --set-default
   cline "jaké MCP nástroje máš k dispozici?"

Hotový příklad s adresou vaší instance najdete také na stránce
``/view/cline`` (karta „Nejjednodušší: mcprack-sync-cline“).

Co zapisuje
-----------

Všechny soubory jsou v ``~/.cline/data/settings/`` (``$CLINE_DIR/data/settings/``,
je-li ``CLINE_DIR`` nastaveno) a vznikají s právy ``0600``:

``cline_mcp_settings.json``
   Jedna položka ``streamableHttp`` za každý server, který mcprack pošle
   (výchozí je jediný agregovaný ``mcprack``). Vaše vlastní lokální servery
   zůstanou. U spravované položky se zachová, co jste nastavili v Cline —
   ``disabled``, ``autoApprove``, ``alwaysAllow``, ``timeout``.

``providers.json``
   Doporučené LLM (např. ``openai-compatible`` na
   ``http://10.11.182.105:8080/v1``) ve stejném tvaru, jaký zapisuje
   ``cline auth``. Výchozím poskytovatelem Cline se stane s ``--set-default``,
   nebo když Cline zatím žádný výchozí nemá. Ostatní poskytovatele nemění.
   Jakmile má Cline pro poskytovatele adresu, běžná (časovačem spuštěná)
   synchronizace ji na jinou nezmění — jen varuje; novou adresu přijme
   ``sync --set-default``.

``models.json``
   Velikost kontextu modelu, pokud ji mcprack uvádí.

.. note::

   Cline neexpanduje ``${VAR}`` v URL ani hlavičkách serveru. Soubor proto
   obsahuje vaši osobní přístupovou URL — nebo, při zapnutém OAuth, váš token
   v hlavičce ``Authorization``. Nesdílejte ho; při úniku token v mcpracku
   zneplatněte.

Synchronizace
-------------

.. code-block:: bash

   mcprack-sync-cline sync                 # servery + LLM
   mcprack-sync-cline sync --set-default   # LLM i jako výchozí poskytovatel
   mcprack-sync-cline sync --no-llm        # jen servery
   mcprack-sync-cline sync --dry-run
   mcprack-sync-cline status

Automatické aktualizace
-----------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-cline.timer

Administrátor: doporučené LLM
-----------------------------

V ``/etc/mcprack/env``:

.. code-block:: bash

   RECOMMENDED_AGENT=cline                                 # výchozí
   RECOMMENDED_LLM_BASE_URL=http://10.11.182.105:8080/v1
   RECOMMENDED_LLM_MODEL=/var/lib/llm/Qwen3.5-9B-Q6_K.gguf
   RECOMMENDED_LLM_CONTEXT_WINDOW=65536                    # volitelné
   #RECOMMENDED_LLM_PROVIDER=openai-compatible             # výchozí
   #RECOMMENDED_LLM_API_KEY=none                           # dostane ho každý uživatel!

Uživatelé to vidí v katalogu (karta *Cline CLI* je první a označená
*Doporučeno*), přes ``GET /api/v1/me/agent`` a nástroj management MCP serveru
``mcprack_get_recommended_agent``. Nastavení uživatele ověříte příkazem
``mcprack user config verify UŽIVATEL cline``.

S LLM gateway (:doc:`../howto/llm-gateway`) zapíše ``mcprack-sync-cline`` do
Cline **všechny** modely, které smíte používat, i s cenou (``pricing`` v
``models.json``), takže Cline ukazuje odhad nákladů úlohy a model přepnete
přímo v Cline. Pro gateway si nástroj vydá vlastní klíč
(``POST /api/v1/me/llm-key``) a obnoví ho, když vyprší; synchronizační token
proto potřebuje navíc scope ``llm:access``. Přechod z přímé adresy LLM na
gateway je změna adresy: jednou spusťte
``mcprack-sync-cline sync --set-default``.

Bez synchronizačního nástroje
-----------------------------

*Zobrazit a kopírovat* na kartě Cline ukáže odpovídající příkazy:

.. code-block:: bash

   cline mcp add mcprack '<vaše agregovaná URL>' --transport streamableHttp --yes
   cline auth -p openai-compatible -b http://10.11.182.105:8080/v1 -m /var/lib/llm/Qwen3.5-9B-Q6_K.gguf -k none

Windows
-------

Na Windows viz oddíl *Windows* v :doc:`mcprack-client`.
Konfigurace: ``%USERPROFILE%\.cline\data\settings\``
