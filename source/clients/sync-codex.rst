mcprack-sync-codex
==================

.. image:: /_static/logos/codex.png
   :alt: logo codex
   :width: 96px
   :align: right

``mcprack-sync-codex`` nastaví z mcpracku `OpenAI Codex
<https://github.com/openai/codex>`_: MCP servery, které jste si vybrali, a vaše
Agent Skills. Postaveno na :doc:`mcprack-client`. Samotný Codex (CLI, rozšíření
pro IDE nebo desktopová aplikace ChatGPT) se instaluje zvlášť. LLM bránu
mcpracku Codex nepoužije: vyžaduje Responses API, které brána nenabízí.

Instalace a nastavení
---------------------

V mcpracku si vytvořte osobní API token se scope ``config:read`` a
``proxy:access``. Codex k MCP serverům přistupuje s tímto tokenem přes relay
mcpracku, proto je ``proxy:access`` nutný.

.. code-block:: bash

   sudo apt install mcprack-sync-codex
   mcprack-sync-codex configure --url https://mcprack.example.com   # zeptá se na token
   mcprack-sync-codex sync
   codex mcp list

Co zapisuje
-----------

Konfigurace je v ``~/.codex`` (nebo v ``$CODEX_HOME``, je-li nastaveno; musí to
být existující adresář):

``config.toml``
   Tabulky ``[mcp_servers.<jméno>]`` s ``url`` a
   ``bearer_token_env_var = "MCPRACK_TOKEN"``. Komentáře, ostatní tabulky, vaše
   vlastní servery a vaše nastavení jednotlivých serverů (``enabled``, časové
   limity, ``enabled_tools``, …) zůstávají. Komentáře stojící hned za
   odebíraným serverem, před další tabulkou, patří k němu a zmizí s ním.
   Předchozí soubor zůstává v ``config.toml.bak``.

``.env``
   ``MCPRACK_TOKEN``, práva ``0600``. V ``config.toml`` je jen jméno proměnné.

Skills se zapisují do ``~/.agents/skills``, viz :doc:`/howto/skills`.

Synchronizace
-------------

.. code-block:: bash

   mcprack-sync-codex sync
   mcprack-sync-codex sync --dry-run
   mcprack-sync-codex status

Po synchronizaci Codex restartujte.

Automatické aktualizace
-----------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-codex.timer
