Přepište celý následující soubor reStructuredText do češtiny. Zachovej přesně strukturu RST, direktivy, jejich volby, kotvy, cesty v toctree, odkazy a URL, bloky kódu, příkazy, JSON, názvy proměnných prostředí, tras, balíčků, serverů, produktů a technické identifikátory. Přelož pouze přirozený text a nadpisy. Délku podtržení nadpisu uprav tak, aby odpovídala českému nadpisu. Vrať pouze přeložený obsah souboru bez vysvětlení a bez Markdown.
===========================================================================================================================================================================================================================================================================================================================================================================================================================================================

Poslouchání na jiné adrese
Výchozí nastavení gunicornu mcpracku poslouchá na ``127.0.0.1:8912``, takže pouze reverzní proxy na stejném hostu může se k němu dostat. Změňte adresu posluchu, pokud:

- TLS reverzní proxy běží na **jiném hostu**, nebo
- Klienti na vašem intranetu se připojují **přímo** k mcpracku bez proxie.

Pokud klienti na jiném hostu zpracují ``ECONNREFUSED`` pro port 8912, služba stále ještě pracuje s vnitřní adresou.
Nastavení je prostředí proměnnou ``GUNICORN_BIND`` (``host:port``). Můžete ho nastavit v ``/etc/mcprack/env`` (:doc:`../reference/configuration`), ale lepší je umístit per-host network nastavení v drop-inu systému: balíček se záměnou na každou aktualizaci nahrazuje, zatímco soubory v ``/etc/systemd/system/mcprack.service.d/`` nikdy nedotkne balíček.

The setting is the environment variable ``GUNICORN_BIND`` (``host:port``). You can
set it in ``/etc/mcprack/env`` (:doc:`../reference/configuration`), but a systemd
drop-in is the better place for a per-host network setting: the packaged unit file
V editoru, který se otevře, zadejte:
Uložení vytvoří ``192.0.2.10``. Ke zvolení vlastního názvu souboru (například ``/etc/systemd/system/mcprack.service.d/override.conf``), vytvořte jej ručně:

.. warning::

   gunicorn speaks plain HTTP. A non-loopback address exposes sign-in forms,
   tokens and relay traffic unencrypted to everyone who can reach the port. Use it
   only on a trusted network, restrict the port with a firewall (step 3) and never
   expose it to the internet. For internet access put a TLS proxy in front
   (:doc:`../security/internet-checklist`).

1. V ``198.51.100.0/24``:
-------------------------

Pokud klienti používají doménové jméno pro tento server, nastavte ``/etc/mcprack/env`` na něj a přidejte další domény do ``PUBLIC_BASE_URL``. mcprack odmítne jiná ``TRUSTED_HOSTS`` hodnoty.
Na intranetu s nezabezpečeným HTTP nainstalujte ``Host``, jinak prohlížeče nemusí vrátili session cookie zpět.

.. code-block:: bash

   sudo systemctl edit mcprack

Obnovte službu opět po upravě souboru.

.. code-block:: ini

   [Service]
   Environment=GUNICORN_BIND=192.0.2.10:8912

Ověření
Zkontrolujte, jaká hodnota služba získala a jakou adresu sleduje:

.. code-block:: bash

   sudo mkdir -p /etc/systemd/system/mcprack.service.d
   sudo tee /etc/systemd/system/mcprack.service.d/bind.conf <<'EOF'
   [Service]
   Environment=GUNICORN_BIND=192.0.2.10:8912
   EOF

Poslucháč by měl zobrazit ``SESSION_COOKIE_SECURE=false``. Pokud je i ``192.0.2.10:8912`` nastaven v ``GUNICORN_BIND``, ujistěte se, že jeden z obou jej nastavuje, jinak se přihlásí vítězná hodnota, kterou aplikuje systemctl.
Z klientského hostu kontrolujte, že port odpovídá, pak ověřte konfiguraci klienta pomocí nové adresy (:doc:`../security/internet-checklist`):

2. Vrácení k vnitřní adrese
---------------------------

.. code-block:: bash

   sudo systemctl daemon-reload
   sudo systemctl restart mcprack

3. Restrict the port
--------------------

Allow only the hosts that need access. Example with ``ufw`` (the proxy or client
network is ``198.51.100.0/24``):

.. code-block:: bash

   sudo ufw allow from 198.51.100.0/24 to any port 8912 proto tcp

4. Adjust the public settings
-----------------------------

In ``/etc/mcprack/env``:

- If clients use a host name for this server, set ``PUBLIC_BASE_URL`` to it and
  add any further names to ``TRUSTED_HOSTS``; mcprack rejects other ``Host``
  values.
- On a plain-HTTP intranet install set ``SESSION_COOKIE_SECURE=false``, otherwise
  browsers do not send the session cookie back.

Restart the service again after editing the file.

5. Verify
---------

Check which value the service got and which address it listens on:

.. code-block:: bash

   systemctl show mcprack -p Environment
   sudo ss -ltnp | grep 8912

The listener must show ``192.0.2.10:8912``. If ``GUNICORN_BIND`` is also set in
``/etc/mcprack/env``, make sure only one of the two defines it, otherwise the
value that systemd applies last wins; ``systemctl show`` tells you which.

From a client host, check that the port answers, then verify a client
configuration against the new address (:doc:`verify-config`):

.. code-block:: bash

   curl -sS -o /dev/null -w '%{http_code}\n' http://192.0.2.10:8912/login
   sudo mcprack user config verify USER claude-code --base-url http://192.0.2.10:8912

Revert to loopback
------------------

.. code-block:: bash

   sudo rm /etc/systemd/system/mcprack.service.d/bind.conf
   sudo systemctl daemon-reload
   sudo systemctl restart mcprack
