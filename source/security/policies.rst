Nastavení pro příkazy, URLy a instalace
=======================================

Registrováný server běží nebo se kontaktuje hostem mcprack. Pouze správci registrují servery, ale potřebný je právě správce, takže přímé zneužití je zavřeno.
Příkazy
Vždy odmítnuté, pokud je server uložen *a* pokud je jeho proces spuštěn (tedy řádek napsaný přímo do databáze se neunikne):

příkaz v `/tmp`, `/var/tmp`, `/dev/shm`, `/run/user`, `/proc` nebo
------------------------------------------------------------------

  `/dev` — hodnoceno podle normalizované cesty (`/usr/bin/../../tmp/x` je `/tmp/x`)
  a na kam skutečně vede symbolická odkaz;

- a command in ``/tmp``, ``/var/tmp``, ``/dev/shm``, ``/run/user``, ``/proc`` or
  ``/dev`` — judged on the normalised path (``/usr/bin/../../tmp/x`` is ``/tmp/x``)
  and on where a symbolic link really leads;
- Režim s nízkou chybovou tolerance
- Nastavení tohoto (oddělované čárkami nebo tečkou oddělenými absolutní adresy) umožňuje příkazu se nacházet ve jednom z nich; neupravené jméno jako `uvx` je vyhledáno na `PATH` nejprve. Zahrněte `/var/lib/mcprack/instaly` pokud používáte instalační balíček.

   Seznam povolených adres nemůže zabezpečit sami sebou bezpečný příkaz: `/usr/bin` obsahuje také shellové prostředí a interpretery. Pouze zabrání předání zatíženého balíčku; nezaměňuje to důvěřování serverům, které registrujete.

URLy
~~~~

.. code-block:: bash

   ALLOWED_COMMAND_DIRS=/usr/bin,/usr/local/bin,/var/lib/mcprack/installs

Adresa serveru musí být `http` nebo `https`, musí nemít přihlašovací údaje (by byly uloženy a zaznamenány ve jasném textu), a nemusí ukazovat:
adresy lokálního sítě (`169.254.0.0/16`, `fe80::/10`) — kde žijí služby metadata cloudu — v libovolné verzi, jakou akceptuje rozesívač (`2852039166`, `0xa9fea9fe`, `::ffff:169.254.169.254`);
adresy služeb metadata cloudu;

.. important::

   A directory allowlist cannot make a command safe by itself: ``/usr/bin`` also
   holds shells and interpreters. It keeps a *dropped payload* out; it does not
   replace trusting the servers you register.

Ověřování uživatele
-------------------

Viz :doc:`../concepts/access-control`. Názvy zpracovávající procesy jsou vždy odmítnuty; překrytí údajů představuje zadržení šifrového klíče.
Instalátor

- link-local addresses (``169.254.0.0/16``, ``fe80::/10``) — where cloud metadata
  services live — in any spelling the resolver accepts (``2852039166``,
  ``0xa9fea9fe``, ``::ffff:169.254.169.254``);
- (:doc:`../concepts/relay-and-tokens`), odpověď upravená v bufferu je omezena na 16 MiB a maximálně tři servery spouští současně za pracovníkem.
- ``0.0.0.0`` / ``::`` and multicast.

The check runs at registration and again at the moment the relay connects, so a
server saved earlier is covered too. ``BACKEND_ALLOW_LINK_LOCAL=true`` allows
link-local backends.

.. note::

   Host *names* are not resolved when checked, so a name that resolves to a
   forbidden address later is not caught (DNS rebinding). Combine the policy with an
   egress filter for the ``mcprack`` user:

   .. code-block:: text

      table inet mcprack_egress {
        chain output {
          type filter hook output priority 0; policy accept;
          meta skuid mcprack ip daddr 169.254.0.0/16 reject
          meta skuid mcprack ip6 daddr fe80::/10 reject
        }
      }

Per-user overrides
------------------

See :doc:`../concepts/access-control`. Process-altering names are always refused; an
endpoint override withholds the shared secrets.

The installer
-------------

*Admin → Install* takes registry package names only (no URLs, paths or VCS
references), runs without a shell, requires an exact version
(``INSTALL_REQUIRE_PINNED``), installs wheels only for pip
(``INSTALL_ALLOW_SOURCE_BUILDS``) and never runs npm lifecycle scripts.

Relay limits
------------

Only protocol headers cross the relay in both directions
(:doc:`../concepts/relay-and-tokens`), a buffered answer is limited to 16 MiB and
at most three servers start at the same time per worker.
