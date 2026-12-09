Spojování kódu Claude
=====================

Claude Code reads MCP servers from three scopes: ``local`` (the default of
``claude mcp add``, stored for the current project), ``project`` (a ``.mcp.json`` in
the repository) and ``user`` (all your projects). mcprack generates a dedicated
format for it, ``claude-code``, that contains **no secret**.

The generated file
------------------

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

The URL is the plain relay route; the credential is read by Claude Code from the
``MCPRACK_TOKEN`` environment variable (``${VAR}`` is expanded in ``url`` and
``headers``). So the file can be committed as ``.mcp.json``. The variable has our
own name on purpose: Claude Code reads credential-looking variables such as
``ANTHROPIC_API_KEY`` or ``NPM_TOKEN`` as empty inside the headers of a remote
server.

Step by step
------------

.. figure:: /_static/screenshots/tokens.png
   :alt: API tokeny
   :width: 100%

   API tokeny

1. URL je jednoduchá trasa pro relaj; oprávnění se čtou Claude Codem z proměnné prostředí `MCPRACK_TOKEN` (`${VAR}` se rozšiřuje v `url` a `headers`). Tímto způsobem může soubor být upraven jako `.mcp.json`. Proměnná má vlastní název důvodem, aby Claude Code četl jako prázdné v hlavičce serveru vzdáleného vzdáleného API klíče, jako `ANTHROPIC_API_KEY` nebo `NPM_TOKEN`.
Krok po kroku
2. **Vytvoření tokenu** s rozsahem `proxy:access` (nabídka → API tokeny, nebo `POST /api/v1/tokens`). Má vypršet po 90 dnech, pokud si nevybere jinak.
**Exportovat jej** do místa, kde začíná Claude Code — profil oblasti škélu, direnv, správce tajných klíčů; ne do repozitáře:

   .. code-block:: bash

      export MCPRACK_TOKEN=mcr_...

3. **Add the aggregate server**, either by saving the download as ``.mcp.json``
   (project scope; Claude Code asks each person to approve a project server once),
   or with the command from the *View & Copy* page:

   .. code-block:: bash

        claude mcp add --transport http --scope user mcprack \
           https://mcprack.example.com/proxy/mcp/aggregate \
          --header "Authorization: Bearer $MCPRACK_TOKEN"

   4. In Claude Code run ``/mcp`` to see the aggregate connection. Its tools,
      resources and prompts are namespaced by MCP server name.

With OAuth enabled
------------------

When ``OAUTH_ENABLED=true`` the generated file has **no** ``headers``: Claude Code
runs the sign-in itself (``/mcp`` → authenticate, or ``claude mcp login``). Ask for
the header anyway with ``?auth=token``. See :doc:`enable-oauth`.

Když `OAUTH_ENABLED=true`, vygenerovaný soubor **neobsahuje** `headers`: Claude Code provede samotné přihlášení (`/mcp` → autentikace, nebo `claude mcp login`). Nechť si vyžádáte přesně ten hlavičkový řetězec i tak pomocí `?auth=token`. Viz `enable-oauth`.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

.. code-block:: bash

   sudo mcprack user config verify alice claude-code

Ověřit před zkoušením uživateli

If a server shows ``failed``
----------------------------

.. code-block:: bash

   MCPRACK_TOKEN=mcr_... mcprack-mcp-probe --bearer --tools \
       https://mcprack.example.com/proxy/mcp/8

sudo mcprack user config verify alice claude-code
:doc:`../reference/troubleshooting`.
