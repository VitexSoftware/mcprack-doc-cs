Politiky pro příkazy, URL a instalace
=====================================

Registrovaný server spouští nebo kontaktuje stroj s mcprackem. Servery registrují
jen administrátoři, ale právě administrátorský účet útočník chce, proto jsou
zřejmá zneužití zavřená.

Příkazy
-------

Vždy se odmítnou, a to při uložení serveru **i** při spuštění jeho procesu (takže
je neobejde ani záznam zapsaný přímo do databáze):

- příkaz v ``/tmp``, ``/var/tmp``, ``/dev/shm``, ``/run/user``, ``/proc`` nebo
  ``/dev`` — posuzuje se normalizovaná cesta (``/usr/bin/../../tmp/x`` je
  ``/tmp/x``) i to, kam skutečně vede symbolický odkaz;
- relativní cesta obsahující ``/``;
- příkaz s nulovým bajtem nebo koncem řádku.

``COMMAND_ALLOW_VOLATILE_DIRS=true`` první pravidlo ruší pro účely vývoje.

Přísný režim
~~~~~~~~~~~~

.. code-block:: bash

   ALLOWED_COMMAND_DIRS=/usr/bin,/usr/local/bin,/var/lib/mcprack/installs

Je-li nastaveno (absolutní adresáře oddělené čárkou nebo dvojtečkou), musí příkaz
ležet v některém z nich; holé jméno jako ``uvx`` se nejprve vyhledá v ``PATH``.
Používáte-li instalátor balíčků, přidejte ``/var/lib/mcprack/installs``.

.. important::

   Seznam povolených adresářů sám příkaz bezpečným neudělá: ``/usr/bin``
   obsahuje i shelly a interpretry. Zabrání spuštění *podstrčeného souboru*;
   nenahrazuje důvěru v servery, které registrujete.

URL
---

URL serveru musí být ``http`` nebo ``https``, nesmí obsahovat přihlašovací údaje
(uložily by se a zapsaly do logů v čitelné podobě) a nesmí mířit na:

- link-local adresy (``169.254.0.0/16``, ``fe80::/10``) — tam běží služby
  cloudových metadat — v jakémkoli zápisu, který resolver přijme
  (``2852039166``, ``0xa9fea9fe``, ``::ffff:169.254.169.254``);
- názvy hostitelů cloudových metadat;
- ``0.0.0.0`` / ``::`` a multicast.

Kontrola proběhne při registraci a znovu v okamžiku, kdy se relé připojuje, takže
pokrývá i dříve uložené servery. ``BACKEND_ALLOW_LINK_LOCAL=true`` link-local
backendy povolí.

.. note::

   *Jména* hostitelů se při kontrole nepřekládají, takže jméno, které se později
   přeloží na zakázanou adresu, se nezachytí (DNS rebinding). Politiku doplňte
   filtrem odchozího provozu pro uživatele ``mcprack``:

   .. code-block:: text

      table inet mcprack_egress {
        chain output {
          type filter hook output priority 0; policy accept;
          meta skuid mcprack ip daddr 169.254.0.0/16 reject
          meta skuid mcprack ip6 daddr fe80::/10 reject
        }
      }

Hodnoty přepsané uživatelem
---------------------------

Viz :doc:`../concepts/access-control`. Názvy měnící chování procesu se odmítají
vždy; přepsání endpointu zadrží sdílená tajemství.

Instalátor
----------

*Admin → Install* přijímá jen názvy balíčků z registru (žádné URL, cesty ani
odkazy na VCS), běží bez shellu, vyžaduje přesnou verzi
(``INSTALL_REQUIRE_PINNED``), u pipu instaluje jen wheely
(``INSTALL_ALLOW_SOURCE_BUILDS``) a nikdy nespouští skripty životního cyklu npm.

Limity relé
-----------

Oběma směry procházejí relé jen hlavičky protokolu
(:doc:`../concepts/relay-and-tokens`), bufferovaná odpověď je omezena na 16 MiB a
v jednom pracovním procesu startují současně nejvýše tři servery.
