Rychlý start
============

Tato stránka vás dovede od čisté instalace Debianu nebo Ubuntu k funkční instanci
s jedním MCP serverem a jedním připojeným klientem.

1. Instalace
------------

.. code-block:: bash

   sudo apt install mcprack mcp-server-filesystem mcprack-mcp-server-filesystem

Balíček vytvoří systémového uživatele ``mcprack``, vygeneruje ``SECRET_KEY`` do
``/etc/mcprack/env``, založí prvního administrátora ``admin`` a jeho heslo zapíše
do ``/etc/mcprack/admin-credentials`` (čitelné jen pro roota). Doprovodný balíček
``mcprack-mcp-server-filesystem`` zaregistruje filesystem server do katalogu (viz
:doc:`servers/companion-packages`).

2. Otevření portálu
-------------------

mcprack naslouchá jen na ``127.0.0.1:8912`` (jak to změnit, popisuje
:doc:`howto/change-listen-address`). Předřaďte mu reverzní proxy s TLS (hotový
virtual host pro Apache najdete v :doc:`security/internet-checklist`) a nastavte
veřejnou adresu:

.. code-block:: bash

   sudoedit /etc/mcprack/env
   #   PUBLIC_BASE_URL=https://mcprack.example.com
   sudo systemctl restart mcprack

Přihlaste se jako ``admin``. Než budou administrátoři moci používat administraci,
musí si nastavit dvoufaktorové ověření (:doc:`security/two-factor`).

.. figure:: /_static/screenshots/login.png
   :alt: Přihlašovací stránka
   :width: 100%

   Přihlašovací stránka

3. Odběr serveru a připojení Claude Code
----------------------------------------

.. figure:: /_static/screenshots/servers.png
   :alt: Stránka MCP servers: vyberte servery, které půjdou do agregovaného endpointu
   :width: 100%

   Stránka MCP servers: vyberte servery, které půjdou do agregovaného endpointu

1. Otevřete *MCP servers*, přepněte *Filesystem MCP Server* na *Subscribe* (uloží se okamžitě).
   Pokud vám administrátor přístup nepovolil, otevřete kartu serveru a požádejte
   o něj.
   Pod názvem každého serveru je uvedeno, k čemu slouží; technický název se
   zobrazí po najetí myší na název.
2. Vraťte se na přehled. Ukazuje agregovanou URL a servery, které jsou přes ni
   dostupné.
3. Vytvořte API token se scope ``proxy:access`` (uživatelské menu → API tokens).
4. Na své pracovní stanici spusťte:

.. code-block:: bash

   export MCPRACK_TOKEN=mcr_...
      claude mcp add --transport http --scope user mcprack \
         https://mcprack.example.com/proxy/mcp/aggregate \
       --header "Authorization: Bearer $MCPRACK_TOKEN"

Přesné příkazy pro vaše servery najdete na stránce *Konfigurace klienta* po výběru klienta
``claude-code``. Viz :doc:`howto/connect-claude-code`.

.. figure:: /_static/screenshots/overview.png
   :alt: Přehled: agregovaná URL a vaše servery
   :width: 100%

   Přehled: agregovaná URL a vaše servery

Chcete-li, aby mcprack mohl spravovat AI agent, zapněte OAuth. Každý nový účet
pak má skupinu serverů **MCPRack** se serverem ``mcprack-management``: agenta
připojte na URL skupiny zobrazenou na stránce *Skupiny serverů*. Agent pak může
přihlašovat odběry serverů a udržovat vaše skupiny i osobní konfiguraci.
Účtům založeným dříve přidá správce stejnou skupinu příkazem
``sudo mcprack user starter-group --all``. Viz
:doc:`howto/manage-with-ai-agent`.

4. Ověření
----------

.. code-block:: bash

   sudo mcprack user config verify alice claude-code

Příkaz udělá totéž co klient (``initialize`` a poté ``tools/list``) proti
agregovanému endpointu. Přepínačem ``--server filesystem`` vyzkoušíte jeden
odebíraný server přes jeho samostatné relé.

Další kroky
-----------

- :doc:`howto/register-server` — přidejte vlastní servery
- :doc:`howto/grant-access` — řiďte, kdo co vidí
- :doc:`security/overview` — co nastavit, než mcprack vystavíte do sítě
