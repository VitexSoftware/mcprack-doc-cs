mcprack-klient
==============

``mcprack-client`` je sdílená knihovna za širým tím, co nabízí nástroje ``mcprack-sync-*``. Je to knihovna pythonová standardní knihovny. Jeho úkol: stažení konfigurace uživatele z mcprack a slučování se vlastní konfigurační soubor klienta, bezpečně.
Obvykle se instaluje jeden ze sync nástrojů (``mcprack-sync-claude``, ``-cursor``, ``-vscode``); tuto stránku popisuje, co mají všechny společné.
Nastavení

You normally install one of the sync tools (``mcprack-sync-claude``, ``-cursor``,
``-vscode``); this page documents what they have in common.

MCPRACK_URL=https://mcprack.example.com
---------------------------------------

MCPRACK_TOKEN=mcr_...
MCPRACK_TRUSTED_ORIGINS=https://other.example.com       #volitelný

.. code-block:: bash

   MCPRACK_URL=https://mcprack.example.com
   MCPRACK_TOKEN=mcr_...
   MCPRACK_TRUSTED_ORIGINS=https://other.example.com   # optional
   MCPRACK_ALLOW_INSECURE=1                            # optional

MCPRACK_ALLOW_INSECURE=1                                #volitelný
Vytvořte soubor pomocí `configure`; udejte token jako soubor nebo při zástupném příkazu (hodnota `--token` by byla viditelná v seznamu procesů):

.. code-block:: bash

   mcprack-sync-claude configure --url https://mcprack.example.com --token-file ~/.config/mcprack/token
   mcprack-sync-claude configure --url https://mcprack.example.com          # prompts

Create the API token in mcprack (user menu → API tokens); the ``config:read`` scope
is enough.

mcprack-sync-claude configure --url https://mcprack.example.com              #prompts
-------------------------------------------------------------------------------------

1. The tool fetches ``/api/v1/me/config/<client>``.
2. It **validates the whole answer** (below). If anything is wrong nothing is
   written and the exit status is ``3``.
3. It merges: servers mcprack manages are added or updated, servers mcprack
   managed before and no longer selects are removed, everything else in the file
   (preferences, servers you added yourself) is kept. ``--replace`` replaces the
   whole servers map instead.
4. Konfigurace se zapisuje do souborů, kde položka s `command` je **program, který klient spouští**. Tudíž tampered odpověď nemůže přidat jeden. Pouze to, co skutečně posílá mcprack, se přijímá:

položky složené z `type` (``configure`` nebo ``--token``, `url` a `headers` pouze – nikdy `command`, `args`, `env`, `cwd`);
---------------------------------------------------------------------------------------------------------------------------

`url` s tím samým původem jako `MCPRACK_URL` (schéma, host, port). Pokud mcprack staví svoje URLy z `PUBLIC_BASE_URL`, který se od adresy, na kterou dosáhnete, liší, uveďte je v `MCPRACK_TRUSTED_ORIGINS` (nebo `configure --trusted-origin`);
žádné `\${VAR}` nebo `\${env:VAR}` v `url` nebo hlavičce, protože klienty tyto od životního prostředí nahrazují. Jediný výjimek je `Authorization: Bearer \${MCPRACK_TOKEN}`;
hlavičky, jejichž názvy jsou jednoduchými tokeny RFC 7230, jednořádkové hodnoty;

- entries consisting of ``type`` (``http`` or ``sse``), ``url`` and ``headers``
  only — never ``command``, ``args``, ``env``, ``cwd``;
- a ``url`` on the **same origin** as ``MCPRACK_URL`` (scheme, host, port). If mcprack
  builds its URLs from a ``PUBLIC_BASE_URL`` that differs from the address you
  reach it on, list it in ``MCPRACK_TRUSTED_ORIGINS`` (or ``configure
  --trusted-origin``);
- no ``${VAR}`` or ``${env:VAR}`` in a ``url`` or header, because clients substitute
  those from your environment. The one exception is
  ``Authorization: Bearer ${MCPRACK_TOKEN}``;
- header names that are plain RFC 7230 tokens, single-line values;
- server names of 1–64 letters, digits, ``.``, ``_``, ``-`` or space.

Transport
---------

The token is sent only over ``https`` or to loopback. Plain ``http`` to another
host needs ``MCPRACK_ALLOW_INSECURE=1`` (``configure --allow-insecure``).
Redirects are never followed (the token must not leave the host you configured),
the answer is limited to 4 MiB and text from the server is stripped of control
characters before it is printed.

Writing the file
----------------

- A backup ``<file>.bak`` is created with mode ``0600`` (it holds everything the
  original does — for ``~/.claude.json`` that includes OAuth tokens).
- A symbolic link is followed: the target is written, the link stays.
- The file's own permissions are kept.
- An answer that changes nothing does not touch the file.
- If the client saved the file while the tool was merging (Claude Code rewrites
  ``~/.claude.json`` constantly) the merge is redone on top of the newer content,
  up to three times.

Exit status
-----------

.. list-table::
   :widths: 10 90

   * - 0
     - Success (or ``--dry-run``)
   * - 1
     - Network, API or file error
   * - 2
     - Missing settings
   * - 3
     - The answer was refused by validation; nothing was written
