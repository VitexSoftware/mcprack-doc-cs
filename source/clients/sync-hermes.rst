mcprack-sync-hermes
===================

.. image:: /_static/logos/hermes.png
   :alt: hermes logo
   :width: 96px
   :align: right

``mcprack-sync-hermes`` nastaví z mcpracku `Hermes Agent
<https://github.com/NousResearch/hermes-agent>`_: MCP servery, které jste si
vybrali, i LLM, které váš mcprack doporučuje. Postaveno na
:doc:`mcprack-client`. Samotný Hermes Agent se instaluje zvlášť.

Skupiny serverů
---------------

Do klienta se registrují jen skupiny serverů, které si vyberete, vždy jedna
položka ``mcprack-<skupina>`` za skupinu. Skupiny založíte na
``<mcprack>/groups``. Vyžaduje to ``mcprack-client`` 1.8.0 nebo novější
a aktuální mcprack.

.. code-block:: bash

   mcprack-sync-hermes sync                 # zeptá se na skupiny a nechá si je potvrdit
   mcprack-sync-hermes sync --group NAZEV   # bez dotazů; lze opakovat

Volba se pamatuje. Bezobslužné spuštění použije jen ji a samo žádnou skupinu
nepřidá; bez potvrzené volby nezmění nic. Po synchronizaci v terminálu vám
nástroj nabídne hodinový uživatelský časovač systemd.

Instalace a nastavení
---------------------

V mcpracku si vytvořte osobní API token se scope ``config:read``,
``proxy:access`` a ``llm:access``. Hermes k MCP serverům přistupuje s tímto
tokenem přes relay mcpracku, proto je ``proxy:access`` nutný.

.. code-block:: bash

   sudo apt install mcprack-sync-hermes
   mcprack-sync-hermes configure --url https://mcprack.example.com   # zeptá se na token
   mcprack-sync-hermes sync --set-default
   hermes mcp list

Co zapisuje
-----------

Všechny soubory jsou v ``~/.hermes`` (nebo v ``$HERMES_HOME``, je-li
nastaveno):

``config.yaml``
   ``mcp_servers``, ``providers.mcprack`` a při ``--set-default`` nebo čisté
   instalaci také ``model``. Komentáře, vaše vlastní servery a vaše nastavení
   jednotlivých serverů (``enabled``, ``timeout``, ``tools``, …) zůstávají.

``.env``
   ``MCPRACK_TOKEN`` a ``MCPRACK_LLM_KEY``, práva ``0600``. ``config.yaml``
   se na ně jen odkazuje.

Jakmile má Hermes u poskytovatele ``mcprack`` nějakou adresu, obyčejná
synchronizace (z časovače) ji nezmění, jen upozorní. Novou adresu přijmete
příkazem ``sync --set-default``.

Synchronizace
-------------

.. code-block:: bash

   mcprack-sync-hermes sync                 # servery + LLM
   mcprack-sync-hermes sync --set-default   # LLM i jako výchozí
   mcprack-sync-hermes sync --no-llm        # jen servery
   mcprack-sync-hermes sync --dry-run
   mcprack-sync-hermes status

V běžícím sezení Hermes po synchronizaci použijte ``/reload mcp``.

Automatické aktualizace
-----------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-hermes.timer

Windows
-------

Na Windows viz oddíl *Windows* v :doc:`mcprack-client`.
Konfigurace: ``%LOCALAPPDATA%\hermes\``, ``%HERMES_HOME%``
