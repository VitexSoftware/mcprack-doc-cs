Kontrolní seznam pro instanci přístupnou z internetu
====================================================

1. **Tajemství.** Silný ``SECRET_KEY`` (se slabým se služba nespustí); nastavený
   ``PUBLIC_BASE_URL`` (omezuje také přijímanou hlavičku ``Host``);
   ``GUNICORN_BIND`` ponechaný na ``127.0.0.1``.
2. **Reverzní proxy s TLS** se slepým výchozím virtual hostem, odstraňováním
   předávacích hlaviček a limity velikosti — ukázka níže.
3. **Omezte správu.** ``/admin`` a ``/api/v1/admin`` umí registrovat servery,
   tedy spouštět příkazy. Omezte je podle adresy nebo klientským certifikátem.
4. **Servery povolujte výslovně** (``STRICT_SERVER_PERMISSIONS`` je ve výchozím
   stavu zapnuto) a dávejte přednost OAuth nebo krátkodobým proxy tokenům
   (``PROXY_TOKEN_MAX_AGE_SECONDS``).
5. **Dvoufaktorové ověření** administrátorů (výchozí); zkontrolujte API tokeny
   vytvořené před jeho zavedením.
6. **Politika příkazů**: zvažte ``ALLOWED_COMMAND_DIRS``.
7. **Filtr odchozího provozu** uživatele ``mcprack`` (:doc:`policies`).
8. **fail2ban** nad přístupovým logem Apache.
9. **Zrcadlo auditu odesílané mimo stroj** a ``mcprack audit-verify`` z cronu.
10. **Ověřte** pomocí ``curl -H 'Host: x.invalid' https://<server>/login``
    (požadavek se nesmí dostat k mcpracku) a skutečným e-mailem pro obnovu hesla.

Ukázkový virtual host pro Apache
--------------------------------

Zkopírujte ``/usr/share/doc/mcprack/apache-mcprack.conf`` do
``/etc/apache2/sites-available/mcprack.conf``, upravte jména a cesty
k certifikátům a potom:

.. code-block:: bash

   sudo a2enmod ssl proxy proxy_http headers
   sudo a2ensite mcprack
   sudo systemctl reload apache2

To podstatné:

.. code-block:: apache

   # Unknown Host names land here and go nowhere.
   <VirtualHost *:443>
       ServerName default.invalid
       SSLEngine on
       SSLCertificateFile    /etc/ssl/certs/ssl-cert-snakeoil.pem
       SSLCertificateKeyFile /etc/ssl/private/ssl-cert-snakeoil.key
       <Location "/">
           Require all denied
       </Location>
   </VirtualHost>

   <VirtualHost *:443>
       ServerName mcprack.example.com
       SSLEngine on
       SSLCertificateFile    /etc/letsencrypt/live/mcprack.example.com/fullchain.pem
       SSLCertificateKeyFile /etc/letsencrypt/live/mcprack.example.com/privkey.pem
       SSLProtocol -all +TLSv1.2 +TLSv1.3

       # Never trust what the client says about itself.
       RequestHeader unset X-Forwarded-For
       RequestHeader unset X-Forwarded-Host
       RequestHeader unset X-Forwarded-Proto
       RequestHeader unset X-Forwarded-Prefix
       RequestHeader unset X-Real-IP
       RequestHeader unset Forwarded

       LimitRequestBody      2097152
       LimitRequestFields    50
       LimitRequestFieldSize 8190

       ProxyPreserveHost On
       # MCP responses can be long-lived event streams: do not buffer them.
       ProxyPass        "/" "http://127.0.0.1:8912/" flushpackets=on timeout=60
       ProxyPassReverse "/" "http://127.0.0.1:8912/"

       #<LocationMatch "^/(admin|api/v1/admin)(/|$)">
       #    Require ip 10.0.0.0/8 192.168.0.0/16
       #</LocationMatch>

       RequestHeader set X-Forwarded-Proto "https" env=HTTPS
       Header always set Strict-Transport-Security "max-age=31536000; includeSubDomains"
   </VirtualHost>

Pro proxy povolte časový limit čtení alespoň 60 sekund a nedovolte předřazenému
nginx bufferovat odpovědi ``text/event-stream`` (mcprack posílá
``X-Accel-Buffering: no``). Běží-li proxy na jiném stroji, změňte
``GUNICORN_BIND`` a omezte port jen na tento stroj
(:doc:`../howto/change-listen-address`).

fail2ban
--------

Neúspěšné přihlášení odpoví 200 (znovu formulář) nebo 429, úspěšné 302:

.. code-block:: ini

   # /etc/fail2ban/filter.d/mcprack-login.conf
   [Definition]
   failregex = ^<HOST> \S+ \S+ \[[^\]]+\] "POST /(login|forgot-password|oauth/register)\S* HTTP/[0-9.]+" (200|429)

   # /etc/fail2ban/jail.d/mcprack.conf
   [mcprack-login]
   enabled  = true
   filter   = mcprack-login
   logpath  = /var/log/apache2/mcprack-access.log
   maxretry = 10
   findtime = 10m
   bantime  = 1h

Veřejné demo instance
---------------------

``DEMO_MODE=true`` (s ``DEMO_USERNAME`` a ``DEMO_PASSWORD``) předvyplní
přihlašovací formulář sdíleného účtu. Všechny cesty, které registrují servery,
mění účty nebo hesla či přesouvají tajemství, se odmítají, a to i přes REST API;
přepisování hodnot přijímá jen deklarované názvy a dvoufaktorové ověření ani nové
ověření se nevyžaduje. Nikdy ho nepoužívejte se skutečnými daty.
