mcprack-client
==============

``mcprack-client`` je sdílená knihovna, na které stojí nástroje
``mcprack-sync-*``. Používá jen standardní knihovnu Pythonu. Jejím úkolem je
stáhnout vygenerovanou konfiguraci uživatele z mcpracku a bezpečně ji sloučit
s konfiguračním souborem klienta.

Obvykle se instaluje některý ze synchronizačních nástrojů
(``mcprack-sync-claude``, ``-cursor``, ``-vscode``); tato stránka popisuje, co
mají společné.

Nastavení
---------

``~/.config/mcprack/client.env`` (``0600``; nejprve se čte
``/etc/mcprack/client.env``, proměnné prostředí mají přednost před oběma):

.. code-block:: bash

   MCPRACK_URL=https://mcprack.example.com
   MCPRACK_TOKEN=mcr_...
   MCPRACK_TRUSTED_ORIGINS=https://other.example.com   # volitelné
   MCPRACK_ALLOW_INSECURE=1                            # volitelné

Soubor vytvoříte příkazem ``configure``. Token předejte souborem nebo ho zadejte
na skrytou výzvu (hodnota ``--token`` by byla vidět v seznamu procesů):

.. code-block:: bash

   mcprack-sync-claude configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token
   mcprack-sync-claude configure --url https://mcprack.example.com          # zeptá se

API token vytvoříte v mcpracku (uživatelské menu → API tokeny); stačí scope
``config:read``.

Jak probíhá synchronizace
-------------------------

1. Nástroj stáhne ``/api/v1/me/config/<client>``.
2. **Ověří celou odpověď** (viz níže). Je-li cokoli špatně, nic nezapíše a skončí
   s kódem ``3``.
3. Sloučí ji: servery spravované mcprackem přidá nebo aktualizuje, dříve
   spravované a už nevybrané odstraní a vše ostatní v souboru (předvolby, vámi
   přidané servery) ponechá. Volba ``--replace`` místo toho nahradí celou mapu
   serverů.
4. Zapíše soubor atomicky.

Co se od serveru přijímá
------------------------

Konfigurace se zapisuje do souborů, kde položka s ``command`` znamená
**program, který klient spustí**. Podvržená odpověď proto nesmí mít možnost
takovou položku přidat. Přijímá se jen to, co mcprack skutečně posílá:

- položky složené pouze z ``type`` (``http`` nebo ``sse``), ``url``
  a ``headers`` — nikdy ``command``, ``args``, ``env``, ``cwd``;
- ``url`` se **stejným původem** jako ``MCPRACK_URL`` (schéma, host, port). Pokud
  mcprack sestavuje URL z ``PUBLIC_BASE_URL``, která se liší od adresy, na které
  je pro vás dostupný, uveďte ji v ``MCPRACK_TRUSTED_ORIGINS`` (nebo
  ``configure --trusted-origin``);
- žádné ``${VAR}`` ani ``${env:VAR}`` v ``url`` nebo hlavičce, protože je klienti
  dosazují z vašeho prostředí. Jedinou výjimkou je
  ``Authorization: Bearer ${MCPRACK_TOKEN}``;
- názvy hlaviček jako prosté tokeny podle RFC 7230 a jednořádkové hodnoty;
- názvy serverů o délce 1–64 znaků z písmen, číslic, ``.``, ``_``, ``-``
  a mezery.

Přenos
------

Token se posílá jen přes ``https`` nebo na loopback. Nešifrované ``http`` na jiný
počítač vyžaduje ``MCPRACK_ALLOW_INSECURE=1`` (``configure --allow-insecure``).
Přesměrování se nikdy nenásledují (token nesmí opustit nastavený server),
odpověď je omezena na 4 MiB a text ze serveru se před vypsáním zbaví řídicích
znaků.

Zápis souboru
-------------

- Vytvoří se záloha ``<file>.bak`` s právy ``0600`` (obsahuje vše, co původní
  soubor — u ``~/.claude.json`` i OAuth tokeny).
- Symbolický odkaz se následuje: zapíše se cílový soubor a odkaz zůstane.
- Práva souboru zůstanou zachována.
- Odpověď, která nic nemění, se souboru nedotkne.
- Pokud klient soubor během slučování uložil (Claude Code přepisuje
  ``~/.claude.json`` neustále), sloučení se zopakuje nad novějším obsahem,
  nejvýše třikrát.

Návratové kódy
--------------

.. list-table::
   :widths: 10 90

   * - 0
     - Úspěch (nebo ``--dry-run``)
   * - 1
     - Chyba sítě, API nebo souboru
   * - 2
     - Chybí nastavení
   * - 3
     - Odpověď neprošla ověřením; nic se nezapsalo

Windows
-------

Nástroje ``mcprack-sync-*`` se na Windows instalují z PyPI pomocí ``uv``. Nejdřív v PowerShellu:

.. code-block:: powershell

   winget install --id astral-sh.uv -e

Potom v novém okně PowerShellu, kde už je ``uv`` v ``PATH``:

.. code-block:: powershell

   uv tool install mcprack-sync-claude
   uvx mcprack-sync-claude configure --url https://mcprack.example.com
   uvx mcprack-sync-claude sync

``configure`` se zeptá na osobní API token. ``sync`` spuštěný v terminálu nabídne hodinovou naplánovanou úlohu; odeberete ji takto:

.. code-block:: powershell

   schtasks /Delete /TN mcprack-sync-claude /F

Nastavení nástroje je v ``%USERPROFILE%\.config\mcprack\client.env``. Soubory chrání oprávnění uživatelského profilu.
