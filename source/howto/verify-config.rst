Ověření konfigurace
===================

.. code-block:: bash

   sudo mcprack user config verify USERNAME [CLIENT]

``CLIENT`` je ve výchozím stavu ``claude-code``. Příkaz standardně zkontroluje
agregovaný endpoint uživatele a udělá totéž, co udělá MCP klient:

1. ``initialize`` (s požadavkem na protokol 2025-06-18),
2. ``notifications/initialized``,
3. ``tools/list``.

a vypíše jeden řádek na server:

.. code-block:: text

   OK    mcprack: 12 tool(s), protocol 2025-06-18, 1.4s
   All 1 server(s) verified.

Návratový kód je 0 jen tehdy, když každý server odpověděl s nástroji. Sonda jde
stejnou cestou jako skutečný klient — přes reverzní proxy a TLS, ověření, relé a
MCP server za ním — takže zelený výsledek má vypovídací hodnotu.

Volby
-----

``--base-url URL``
   Otestuje jiný původ se stejnými cestami, například ``http://127.0.0.1:8912``
   pro test samotného mcpracku bez reverzní proxy, a zjistíte tak, který článek
   selhává.

``--server NAME``
   Místo agregovaného endpointu zkontroluje jen tento vybraný server přes jeho
   samostatné relé (volbu lze opakovat). Uživatel musí mít server povolený a
   odebíraný.

``--timeout SECONDS``
   Limit na jeden endpoint; studený start chvíli trvá. Výchozí 60.

``--insecure``
   Povolí odeslání přihlašovacího údaje po nešifrovaném ``http`` na hostitele,
   který není loopback.

Přihlašovací údaje při kontrole
-------------------------------

Pro formát ``claude-code`` příkaz vytvoří token se scope ``proxy:access`` platný
15 minut, použije ho a odstraní (i když kontrola selže). Vytvoření se audituje.
Ostatní formáty nesou přihlašovací údaj v URL, takže se žádný token nevytváří.

Přihlašovací údaj — hlavička Authorization nebo token v cestě URL — se posílá jen
přes ``https`` nebo na loopback; přesměrování se s ním nikdy nenásleduje.

Samostatná sonda
----------------

``mcprack-mcp-probe`` zkontroluje libovolný HTTP endpoint MCP, když máte jen URL:

.. code-block:: bash

   mcprack-mcp-probe https://mcprack.example.com/proxy/mcp/aggregate/<token>
   MCPRACK_TOKEN=... mcprack-mcp-probe --bearer --tools https://mcprack.example.com/proxy/mcp/aggregate
   mcprack-mcp-probe --call list_dir --args '{"path": "."}' URL

``--bearer`` čte token z ``MCPRACK_TOKEN`` (nikdy z příkazového řádku).

.. _verify-with-curl:

Ruční kontrola pomocí curl
--------------------------

Na stroji bez nástrojů mcpracku můžete stejnou výměnu provést pomocí ``curl``.
Samotné ``tools/list`` se odmítne: agregát potřebuje relaci, kterou otevírá
``initialize``. ``MCPRACK_TOKEN`` je token se scope ``proxy:access`` nebo
přístupový token OAuth.

.. code-block:: bash

   URL=https://mcprack.example.com/proxy/mcp/aggregate
   H=(-H 'Content-Type: application/json'
      -H 'Accept: application/json, text/event-stream'
      -H "Authorization: Bearer $MCPRACK_TOKEN")

   # 1. initialize; keep the session identifier from the response headers
   SID=$(curl -sS -D - -o /dev/null -X POST "$URL" "${H[@]}" \
     -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}' \
     | tr -d '\r' | awk 'tolower($1) == "mcp-session-id:" {print $2}')
   H+=(-H "Mcp-Session-Id: $SID" -H 'Mcp-Protocol-Version: 2025-06-18')

   # 2. notifications/initialized (answers with an empty body)
   curl -sS -X POST "$URL" "${H[@]}" \
     -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

   # 3. tools/list
   curl -sS -w '\nHTTP %{http_code}\n' -X POST "$URL" "${H[@]}" \
     -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'

Odpověď může být proud událostí; JSON je pak na řádku ``data:``. Je-li ``SID``
prázdné, zopakujte krok 1 s ``-i`` místo ``-D - -o /dev/null``, abyste viděli
chybu.

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Odpověď
     - Význam
   * - ``400`` "Missing session ID"
     - ``initialize`` selhalo nebo nebyla odeslána ``Mcp-Session-Id``
   * - ``401``
     - Token chybí, vypršel, byl odvolán nebo nemá potřebný scope
   * - ``403``
     - Uživatel nemá žádný server, který by byl vybraný, zapnutý a povolený
   * - ``200`` s ``"tools":[]``
     - Žádný server nepřispěl nástrojem (:ref:`troubleshooting-no-tools`)

.. note::

   ``curl`` dostává token jako argument na příkazovém řádku, takže ho ostatní
   uživatelé stroje vidí v seznamu procesů. Na sdíleném stroji použijte
   ``mcprack-mcp-probe --bearer``.
