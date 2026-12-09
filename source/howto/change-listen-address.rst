Naslouchání na jiné adrese
==========================

Ve výchozím nastavení naslouchá gunicorn aplikace mcprack na ``127.0.0.1:8912``,
takže se k němu dostane jen reverzní proxy na stejném hostu. Adresu naslouchání
změňte, pokud:

- TLS reverzní proxy běží na **jiném hostu**, nebo
- se klienti ve vašem intranetu připojují k mcprack **přímo**, bez proxy.

Pokud klienti na jiném hostu hlásí ``ECONNREFUSED`` pro port 8912, služba je
stále navázaná na adresu loopback.

Nastavení určuje proměnná prostředí ``GUNICORN_BIND`` (``host:port``). Můžete ji
nastavit v ``/etc/mcprack/env`` (:doc:`../reference/configuration`), pro síťové
nastavení konkrétního hostu je ale vhodnější drop-in systemd: unit soubor z balíčku
se při každé aktualizaci balíčku přepíše, zatímco souborů v
``/etc/systemd/system/mcprack.service.d/`` se balíček nikdy nedotkne.

.. warning::

   gunicorn komunikuje nešifrovaným HTTP. Adresa jiná než loopback zpřístupní
   přihlašovací formuláře, tokeny i provoz relé bez šifrování každému, kdo se
   k portu dostane. Používejte ji jen v důvěryhodné síti, omezte port firewallem
   (krok 3) a nikdy jej nevystavujte do internetu. Pro přístup z internetu
   předřaďte TLS proxy (:doc:`../security/internet-checklist`).

1. Vytvořte drop-in
-------------------

Nahraďte ``192.0.2.10`` adresou hostu mcprack v síti, kterou používají klienti:

.. code-block:: bash

   sudo systemctl edit mcprack

V editoru, který se otevře, zadejte:

.. code-block:: ini

   [Service]
   Environment=GUNICORN_BIND=192.0.2.10:8912

Uložením vznikne ``/etc/systemd/system/mcprack.service.d/override.conf``. Chcete-li
název souboru zvolit sami (například ``bind.conf``), vytvořte jej ručně:

.. code-block:: bash

   sudo mkdir -p /etc/systemd/system/mcprack.service.d
   sudo tee /etc/systemd/system/mcprack.service.d/bind.conf <<'EOF'
   [Service]
   Environment=GUNICORN_BIND=192.0.2.10:8912
   EOF

``0.0.0.0:8912`` pro naslouchání na všech adresách použijte jen tehdy, když
firewall omezuje, kdo se může připojit.

2. Načtěte konfiguraci a restartujte službu
-------------------------------------------

.. code-block:: bash

   sudo systemctl daemon-reload
   sudo systemctl restart mcprack

3. Omezte přístup k portu
-------------------------

Povolte jen hosty, které přístup potřebují. Příklad s ``ufw`` (síť proxy nebo
klientů je ``198.51.100.0/24``):

.. code-block:: bash

   sudo ufw allow from 198.51.100.0/24 to any port 8912 proto tcp

4. Upravte veřejná nastavení
----------------------------

V ``/etc/mcprack/env``:

- Pokud klienti používají pro tento server doménové jméno, nastavte na něj
  ``PUBLIC_BASE_URL`` a další jména přidejte do ``TRUSTED_HOSTS``; mcprack jiné
  hodnoty ``Host`` odmítne.
- Při instalaci v intranetu s nešifrovaným HTTP nastavte
  ``SESSION_COOKIE_SECURE=false``, jinak prohlížeče session cookie neodešlou zpět.

Po úpravě souboru službu znovu restartujte.

5. Ověřte
---------

Zkontrolujte, jakou hodnotu služba dostala a na jaké adrese naslouchá:

.. code-block:: bash

   systemctl show mcprack -p Environment
   sudo ss -ltnp | grep 8912

Naslouchající socket musí ukazovat ``192.0.2.10:8912``. Pokud je ``GUNICORN_BIND``
nastavena také v ``/etc/mcprack/env``, zajistěte, aby ji definovalo jen jedno z obou
míst, jinak platí hodnota, kterou systemd použije jako poslední; zjistíte ji
pomocí ``systemctl show``.

Z klientského hostu ověřte, že port odpovídá, a poté ověřte konfiguraci klienta
vůči nové adrese (:doc:`verify-config`):

.. code-block:: bash

   curl -sS -o /dev/null -w '%{http_code}\n' http://192.0.2.10:8912/login
   sudo mcprack user config verify USER claude-code --base-url http://192.0.2.10:8912

Návrat na loopback
------------------

.. code-block:: bash

   sudo rm /etc/systemd/system/mcprack.service.d/bind.conf
   sudo systemctl daemon-reload
   sudo systemctl restart mcprack
