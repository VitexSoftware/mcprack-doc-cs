Instalace
=========

Balíčky pro Debian a Ubuntu
---------------------------

mcprack je zabalen pro Debian 12/13 a Ubuntu 24.04 v repozitáři VitexSoftware.

.. code-block:: bash

   sudo apt install mcprack

Volitelné součásti:

.. code-block:: bash

   sudo apt install python3-fastmcp        # per-user stdio proxies (a Recommends: installed by default)

Pro úložiště tajemství ve Vaultwardenu nainstalujte Bitwarden CLI (``bw``), a
pokud není v ``/usr/bin/bw``, nastavte ``BW_BIN``.

Soubory a adresáře
------------------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Cesta
     - Účel
   * - ``/etc/mcprack/env``
     - Veškeré nastavení (``root:mcprack``, práva ``0640``). Čte ho služba
       i příkaz ``mcprack``.
   * - ``/etc/mcprack/admin-credentials``
     - Vygenerované heslo prvního administrátora (jen pro roota; po použití
       smažte)
   * - ``/var/lib/mcprack``
     - Databáze (ve výchozím stavu SQLite), nainstalované balíčky, stav
       Vaultwardenu ``.bw``
   * - ``/run/mcprack``
     - Dočasný stav proxy procesů jednotlivých uživatelů (tmpfs, ``0700``)
   * - ``/var/log/mcprack``
     - ``access.log``, ``error.log`` a zrcadlo auditu ``audit.log``
   * - ``mcprack.service``
     - Jednotka systemd spouštějící gunicorn (4 pracovní procesy, ``gthread``,
       8 vláken)

Nástroj pro příkazový řádek
---------------------------

``/usr/bin/mcprack`` načte ``/etc/mcprack/env``, pokud ho smí číst, a předá řízení
správcovskému CLI, proto ho spouštějte se ``sudo``:

.. code-block:: bash

   sudo mcprack user list
   sudo mcprack server list

Viz :doc:`reference/cli`.

Nastavení po instalaci
----------------------

Upravte ``/etc/mcprack/env`` a restartujte službu:

.. code-block:: bash

   sudo systemctl restart mcprack

Nastavte alespoň ``PUBLIC_BASE_URL``. Všechny volby jsou uvedeny
v :doc:`reference/configuration`. Instalátor existující ``/etc/mcprack/env``
nikdy nepřepíše.

Databáze
--------

Balíček se přes ``dbconfig-common`` zeptá, který databázový stroj použít: SQLite
(výchozí, ve ``/var/lib/mcprack``), PostgreSQL nebo MySQL/MariaDB (nainstalujte
``python3-psycopg2`` nebo ``python3-pymysql``). Volba skončí v
``SQLALCHEMY_DATABASE_URI`` v ``/etc/mcprack/env``. Migrace proběhnou při
aktualizaci; ručně je spustíte takto:

.. code-block:: bash

   sudo mcprack db upgrade

.. _install-resource-limits:

Limity prostředků
-----------------

Jednotka systemd ``mcprack`` omezuje cgroup celé služby: webovou aplikaci **i
všechny procesy MCP serverů, které spustí**. Balíček má tyto výchozí hodnoty:

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Nastavení
     - Výchozí
     - Význam
   * - ``MemoryMax``
     - ``4G``
     - RAM pro službu a všechny procesy MCP serverů dohromady
   * - ``TasksMax``
     - ``2048``
     - Procesy a vlákna
   * - ``CPUQuota``
     - ``400%``
     - Čtyři jádra CPU
   * - ``LimitNOFILE``
     - ``16384``
     - Otevřené soubory a sokety na proces

Každý vybraný server uživatele běží jako vlastní proces relé plus samotný server,
dohromady asi 150–200 MB, a každé volání Bitwarden CLI (``bw``) po dobu běhu
přidá asi 180 MB. Potřebnou paměť odhadnete takto:

.. code-block:: text

   MemoryMax ≈ 1 GB + 200 MB × users × selected servers in use at the same time

Například dva uživatelé po 15 serverech potřebují asi 7 GB. Nechte místo pro
databázi a zbytek systému: limit blízký celkové RAM stroje už nic nechrání.

Službu, která narazila na limit, zpomalí uvolňování paměti dlouho předtím, než
dojde k ukončení některého procesu. ``bw`` pak zpomalí a klienti hlásí
``Vaultwarden is busy`` (:doc:`reference/troubleshooting`). Aktuální spotřebu a
počet dosažení limitu zjistíte takto:

.. code-block:: bash

   systemctl status mcprack | grep Memory
   cat /sys/fs/cgroup/system.slice/mcprack.service/memory.events

Limit zvyšujte pomocí drop-in souboru, nikdy úpravou jednotky z balíčku, kterou
aktualizace přepíše:

.. code-block:: bash

   sudo systemctl edit mcprack

.. code-block:: ini

   [Service]
   MemoryMax=7G

Nový limit uplatníte okamžitě a bez restartu takto:

.. code-block:: bash

   sudo systemctl set-property --runtime mcprack MemoryMax=7G

Aktualizace z verze 1.6.x
-------------------------

Nejprve zálohujte databázi. Aktualizace provede tyto migrace: verze tokenů a
relací jednotlivých uživatelů, ``materialize_server_permissions``,
``add_login_throttle`` a ``add_user_mfa``. Jsou vratné
(``mcprack db downgrade``).

Co se mění u existujících instalací:

- **Přístup k serverům je nyní výslovný.** ``STRICT_SERVER_PERMISSIONS`` je ve
  výchozím stavu ``true``. Migrace udělí každému existujícímu uživateli servery,
  které jsou v tu chvíli zapnuté, takže nikdo o přístup nepřijde; nové servery a
  noví uživatelé potřebují oprávnění.
- **Po administrátorech se vyžaduje dvoufaktorové ověření**, když poprvé otevřou
  administraci (:doc:`security/two-factor`). V důvěryhodné síti ho můžete odložit
  nastavením ``MFA_REQUIRED_FOR_ADMINS=false``.
- **Nově nastavovaná hesla** musí mít 12 znaků. Stávající hesla fungují dál.
- **Se slabým nebo zástupným ``SECRET_KEY`` se aplikace nespustí.** Klíč vyměňte
  s pomocí ``SECRET_KEY_FALLBACKS`` (:doc:`howto/rotate-secret-key`).
- **Po tokenech administrátorského API vytvořených před aktualizací se kód
  nevyžaduje.** Zkontrolujte je a vyměňte.
- **Staré URL ``/proxy/mcp/<token>/<id>`` fungují dál**, dokud nevyprší nebo
  nespustíte ``mcprack user revoke-tokens``; uživatelé by si měli stáhnout novou
  konfiguraci.
