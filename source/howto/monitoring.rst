Monitorování
============

Zabbix
------

``/health`` (neautentizovaný) zpracovává pouze to, že aplikace a její databáze jsou
spuštěny. Chcete-li předejít selhání MCP serveru před uživateli, ``GET /health/servers`` provádí skutečný MCP handshake (``initialize`` a ``tools/list``) pro každý povolený server a vrátí jeden záznam (``ok``, ``tools``, ``latency_ms``, ``error``). Zadný backend, který spustil selhání, zpraví ``ok: false``, aniž by samotný relé odpovídal 200.
Zapnete ho v ``initialize`` (endpoint odpovídá ``tools/list`` při nezadaném tokenu):
Probes běží jako ``MONITORING_USER_ID`` (pravidelné přihlašovací údaje a přepsaní se vztahují k tomuto uživateli). Server, který potřebuje konfiguraci, kterou tento uživatel chybí, je zpracován jako ``{"pending": true}`` a není upozorněn. Výsledky pocházejí z pozadavku v pozadavcích, nikoli zvnějšku požadavku, takže první volání po restartu vrátí ``/usr/share/doc/mcprack/zabbix/template_mcprack.yaml``.
Balíček poskytuje šablonu Zabbix 7.4 v
``{$MCPRACK.URL}``: **MCPrack prostřednictvím HTTP** (stav, automatická detekce serveru, status, nástroje, latence a poslední chyba, spouští triggers pro staré zprávy a nepřístupný bod; nastavte ``{$MCPRACK.MONITOR_TOKEN}`` a sekretní macrom ``Require ip`` na hostiteli) a **MCPrack prostřednictvím Zabbix agenta** (stav jednotky systemd a expirační datum certifikátu TLS; Zabbix agent 2).

Omezte bod v obráceném proxy (viz komentovaný blok ``OTEL_ENABLED=true`` v ukázkovém vhostu, :doc:`../security/internet-checklist`).
OpenTelemetry

.. code-block:: bash

   MONITORING_TOKEN=<long random string>
   MONITORING_USER_ID=<id of a normal mcprack user used for probing>
   MONITORING_CACHE_TTL=120        # optional, seconds between background refreshes

   curl -H "Authorization: Bearer $MONITORING_TOKEN" https://mcprack.example.com/health/servers

Nastavte ``OTEL_EXPORTER_OTLP_ENDPOINT`` a ``OTEL_SERVICE_NAME``. mcprack zpracovává relayované volání, začátek proxy a generování konfigurace. ``OTEL_EXPORTER_OTLP_PROTOCOL``, ``OTEL_TRACES_SAMPLER`` a ``OTEL_TRACE_UI_URL_TEMPLATE`` jsou opravňující; ``request_id`` vytváří odkaz na vaši UI záznamů záznamů. Záznam auditů se koreluje s výsledkem auditů.
Záznamy
Auditní zrcadlo je v deníku (``grep AUDIT``) a v
``/var/log/mcprack/audit.log``: :doc:`../security/audit-mirror`.
``{"pending": true}``.

The package ships a Zabbix 7.4 template in
``/usr/share/doc/mcprack/zabbix/template_mcprack.yaml``: **MCPrack by HTTP**
(health, per-server discovery with status, tools, latency and last error, triggers
for stale reports and a down endpoint; set ``{$MCPRACK.URL}`` and the secret macro
``{$MCPRACK.MONITOR_TOKEN}`` on the host) and **MCPrack service by Zabbix agent**
(systemd unit state and TLS certificate expiry; Zabbix agent 2).

Restrict the endpoint at the reverse proxy (see the commented ``Require ip`` block
in the sample vhost, :doc:`../security/internet-checklist`).

OpenTelemetry
-------------

Set ``OTEL_ENABLED=true`` and ``OTEL_EXPORTER_OTLP_ENDPOINT``. mcprack traces
relayed calls, proxy starts and configuration generation. ``OTEL_SERVICE_NAME``,
``OTEL_EXPORTER_OTLP_PROTOCOL`` and ``OTEL_TRACES_SAMPLER`` are honoured;
``OTEL_TRACE_UI_URL_TEMPLATE`` makes the audit log link to your trace UI. The
audit ``request_id`` correlates an audit entry with its trace.

Logs
----

.. code-block:: bash

   sudo journalctl -u mcprack -f
   sudo tail -f /var/log/mcprack/error.log

The audit mirror is in the journal (``grep AUDIT``) and in
``/var/log/mcprack/audit.log``: :doc:`../security/audit-mirror`.
