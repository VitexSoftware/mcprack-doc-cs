Architektura
============

Komponenty
----------

.. code-block:: text

   browser / CLI / sync tools ──► reverse proxy (TLS) ──► gunicorn :8912 (mcprack Flask app)
                                                              │
         ┌────────────────────────────────────────────────────┼────────────────────┐
         ▼                       ▼                            ▼                    ▼
     database               secret store              per-user FastMCP       per-server relays
   (users, servers,    (Vaultwarden via bw,          composition process  (stdio processes and
    ACL, requests)      or encrypted local store)       (loopback)          network backends)

- **Webová aplikace** obsluhuje portál (``/``), administraci (``/admin``), REST
  API (``/api/v1``), MCP relé (``/proxy/mcp``) a ověřovaný řídicí endpoint
  (``/mcp/management``).
- **Databáze** uchovává uživatele, servery, oprávnění, výběry, přepsané hodnoty,
  šablony, API a OAuth tokeny, stav omezování přihlášení a auditní záznam.
- **Úložiště tajemství** drží přihlašovací údaje backendů, buď ve Vaultwardenu
  (přes CLI ``bw``), nebo lokálně zašifrované klíčem odvozeným ze ``SECRET_KEY``.
- **Kompozice pro uživatele**: mcprack pro uživatele spustí kompoziční proces
  ``fastmcp`` navázaný na ``127.0.0.1``. Ten připojuje podepsané URL relé
  jednotlivých serverů pod stálými jmennými prostory a po 15 minutách nečinnosti
  skončí. Každý stdio backend dál běží ve vlastním procesu daného uživatele.
- **MCP endpoint pro správu**: tenké řídicí rozhraní ověřované Bearer tokenem,
  které mapuje anotované nástroje na stávající obsluhu REST. Nemá vlastní
  aplikační logiku a nepřijímá cookie z prohlížeče. Ověřená role a scopes filtrují
  ``tools/list`` a každý volaný nástroj tato omezení kontroluje znovu.

Požadavek krok za krokem
------------------------

1. Klient volá ``/proxy/mcp/aggregate`` buď s podepsaným tokenem uživatele
   v cestě, nebo s hlavičkou ``Authorization: Bearer``
   (:doc:`relay-and-tokens`).
2. mcprack určí uživatele a sestaví kompozici ze serverů, které má právě
   vybrané, zapnuté a povolené.
3. Kompozice připojí podepsané relé každého serveru pod jmenným prostorem
   odvozeným z jeho názvu.
4. Relé serveru znovu ověří přístup, dohledá přihlašovací údaje a buď spustí
   proces uživatele (server typu ``command``), nebo se připojí na síťovou
   ``url``.
5. Požadavky a odpovědi procházejí oběma relé jen s hlavičkami protokolu MCP.

U požadavků na správu se AI klient připojí na ``/mcp/management``, mcprack ověří
Bearer údaj a vybraný nástroj zavolá uvnitř procesu odpovídající cestu
``/api/v1``. Web, REST i operace agentů tak procházejí stejnou kontrolou
oprávnění, validací, auditem i prací s tajemstvími.

Ošetření chyb
-------------

Neúspěšné spuštění se zatřídí, aby byla vidět příčina:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Třída
     - Význam
   * - ``spawn_failed``
     - Proces nešlo spustit (chybí binárka, není spustitelná)
   * - ``exited_early``
     - Proces skončil během startu; konec logu je v auditním záznamu
   * - ``startup_timeout``
     - Běží, ale na svém portu včas neodpověděl
   * - ``handshake_error`` / ``http_error``
     - Na ``initialize`` odpověděl chybou
   * - ``no_tools``
     - Spustil se, ale nenabízí žádné nástroje (obvykle spadl při načítání)
   * - ``busy``
     - Startuje příliš mnoho serverů najednou; zkuste to za chvíli
   * - ``forbidden``
     - Příkaz odmítla politika příkazů (:doc:`../security/policies`)

Administrátoři vidí třídu a konec logu instance (Admin → Proxy instances,
auditní záznam); uživatel dostane jen třídu chyby a informaci, na koho se
obrátit, nikdy řádky logu.

Limity
------

- Bufferovaná (nestreamovaná) odpověď backendu může mít nejvýše 16 MiB.
- V jednom pracovním procesu startují současně nejvýše tři MCP servery; ostatní
  čekají až deset sekund (``MCP_COLD_START_CONCURRENCY``,
  ``MCP_COLD_START_WAIT``).
- Uvnitř agregátu má každý backend vlastní časový limit 10 sekund, takže jeden
  zaseknutý server nezablokuje ``tools/list`` celé kompozice. Server, který selže
  nebo včas neodpoví, se vynechá (:ref:`troubleshooting-no-tools`).
- Odpovědi typu server-sent events se posílají průběžně bez bufferování
  (``X-Accel-Buffering: no``). Na samostatný ``GET`` stream protokolu Streamable
  HTTP se u serverů implementovaných přes stdio i Streamable HTTP odpovídá
  ``405``; klienti používají ``POST``.
