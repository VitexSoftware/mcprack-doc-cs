Monitoring
==========

Zabbix
------

``/health`` (bez ověření) hlásí jen to, že aplikace a její databáze běží. Chcete-li
rozbitý MCP server odhalit dřív než uživatelé, ``GET /health/servers`` provede
proti každému zapnutému serveru skutečný MCP handshake (``initialize`` a
``tools/list``) a vrátí pro každý jednu položku (``ok``, ``tools``,
``latency_ms``, ``error``). Backend, který spadl při startu, hlásí
``ok: false``, i když samotné relé stále odpovídá 200.

Zapněte ho v ``/etc/mcprack/env`` (dokud není token nastaven, endpoint odpovídá
``404``):

.. code-block:: bash

   MONITORING_TOKEN=<long random string>
   MONITORING_USER_ID=<id of a normal mcprack user used for probing>
   MONITORING_CACHE_TTL=120        # optional, seconds between background refreshes

   curl -H "Authorization: Bearer $MONITORING_TOKEN" https://mcprack.example.com/health/servers

Sondy běží jako ``MONITORING_USER_ID`` (platí přihlašovací údaje a přepsané
hodnoty tohoto uživatele). Server, který potřebuje konfiguraci, kterou tento
uživatel nemá, se hlásí jako ``ok: null, error: "unconfigured"`` a neupozorňuje
se na něj. Výsledky pocházejí z obnovování na pozadí, nikdy nevznikají během
požadavku, takže první volání po restartu vrátí ``{"pending": true}``.

Tatáž odpověď obsahuje seznam ``llm`` se všemi nastavenými LLM enginy: každý
zapnutý backend, OpenRouter a doporučený LLM, pokud jde o jiný server (adresa na
loopbacku se přeskakuje, znamená stroj klienta). Každý engine se ověřuje dotazem
``GET <base_url>/models`` a hlásí se s ``ok``, ``models``, ``latency_ms`` a
``error``, nikdy s klíčem. Šablona pro Zabbix je sama objeví a vyvolá trigger
úrovně HIGH, když engine selže ve dvou hlášeních po sobě. Engine zastavený
záměrně v mcprack vypněte.

Balíček obsahuje šablonu pro Zabbix 7.4 v
``/usr/share/doc/mcprack/zabbix/template_mcprack.yaml``: **MCPrack by HTTP**
(stav aplikace, discovery jednotlivých serverů se stavem, nástroji, latencí a
poslední chybou, triggery pro zastaralá hlášení a nedostupný endpoint; na
hostiteli nastavte ``{$MCPRACK.URL}`` a tajné makro
``{$MCPRACK.MONITOR_TOKEN}``) a **MCPrack service by Zabbix agent** (stav
jednotky systemd a expirace TLS certifikátu; Zabbix agent 2).

Přístup k endpointu omezte na reverzní proxy (viz zakomentovaný blok
``Require ip`` v ukázkovém virtual hostu,
:doc:`../security/internet-checklist`).

OpenTelemetry
-------------

Nastavte ``OTEL_ENABLED=true`` a ``OTEL_EXPORTER_OTLP_ENDPOINT``. mcprack trasuje
předávaná volání, spouštění proxy a generování konfigurací. Respektuje
``OTEL_SERVICE_NAME``, ``OTEL_EXPORTER_OTLP_PROTOCOL`` a
``OTEL_TRACES_SAMPLER``; ``OTEL_TRACE_UI_URL_TEMPLATE`` doplní do auditního
záznamu odkaz do vašeho prohlížeče trasování. Auditní ``request_id`` propojuje
auditní záznam s jeho trasou.

Logy
----

.. code-block:: bash

   sudo journalctl -u mcprack -f
   sudo tail -f /var/log/mcprack/error.log

Zrcadlo auditu najdete v journalu (``grep AUDIT``) a v
``/var/log/mcprack/audit.log``: :doc:`../security/audit-mirror`.
