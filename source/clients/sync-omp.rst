mcprack-sync-omp
================

.. image:: /_static/logos/omp.png
   :alt: omp logo
   :width: 96px
   :align: right

``mcprack-sync-omp`` sloučí MCP servery, které jste si vybrali v mcprack, do
konfigurace agenta `oh-my-pi <https://github.com/can1357/oh-my-pi>`_ (``omp``).
Staví na :doc:`mcprack-client`. Samotný oh-my-pi se instaluje zvlášť.

Instalace a nastavení
---------------------

V mcprack si vytvořte osobní API token s rozsahy ``config:read`` a
``proxy:access``. S tímto tokenem se omp připojuje k MCP serverům přes relay
mcprack.

.. code-block:: bash

   sudo apt install mcprack-sync-omp
   mcprack-sync-omp configure --url https://mcprack.example.com
   mcprack-sync-omp sync

Potom v omp spusťte ``/mcp list``.

Co zapisuje
-----------

Všechny soubory jsou v ``~/.omp/agent`` (respektuje ``OMP_PROFILE``
a ``PI_CODING_AGENT_DIR``):

``mcp.json``
   Položky ``mcpServers``, které spravuje mcprack. Vaše vlastní servery,
   ``disabledServers`` i vaše nastavení ``enabled`` nebo ``timeout`` zůstávají.

``.env``
   ``MCPRACK_TOKEN``, práva ``0600``. ``mcp.json`` se na něj jen odkazuje.

U instance mcprack s OAuth položky žádný token nenesou; přihlaste se v omp
příkazem ``/mcp reauth <name>``.

Synchronizace
-------------

.. code-block:: bash

   mcprack-sync-omp sync --dry-run
   mcprack-sync-omp sync --no-env
   OMP_PROFILE=work mcprack-sync-omp sync
   mcprack-sync-omp status

Bezpečnost
----------

Na ``${MCPRACK_TOKEN}`` se může odkázat jakákoli MCP konfigurace, kterou omp
načte, včetně té v otevřeném projektu. Nespouštějte omp v nedůvěryhodných
adresářích. Synchronizace odmítne odpověď, která by omp donutila spustit příkaz
nebo přečíst jinou proměnnou prostředí.

Automatické aktualizace
-----------------------

.. code-block:: bash

   systemctl --user enable --now mcprack-sync-omp.timer
