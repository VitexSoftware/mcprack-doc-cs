Zrcadlo auditu
==============

Tabulku auditu může upravit každý, kdo má přístup k databázi, a nic by to
neprozradilo. Proto se každá auditní událost zapisuje **také** jako jeden
ověřitelný řádek na místa, která databáze neovládá:

- **standardní chybový výstup** — journal systemd
  (``journalctl -u mcprack | grep AUDIT``), který můžete odesílat mimo stroj;
- volitelně **soubor**: ve výchozím stavu ``/var/log/mcprack/audit.log``, pokud je
  adresář zapisovatelný (``AUDIT_LOG_FILE=/other/path`` nebo ``off``), rotovaný
  pravidlem logrotate z balíčku.

Řádek obsahuje id záznamu, stejná pole jako záznam (nikdy těla ani přihlašovací
údaje) a MAC (HMAC-SHA-256) s klíčem odvozeným ze ``SECRET_KEY``;
``SECRET_KEY_FALLBACKS`` zachovává ověřitelnost řádků po rotaci. Událost, jejíž
řádek v databázi nešlo zapsat — databáze nedostupná nebo sabotovaná — se přesto
zaloguje s ``"id": null``. ``AUDIT_MIRROR_ENABLED=false`` vypne zrcadlo,
``AUDIT_MIRROR_STDERR=false`` jen kopii do journalu.

Ověření
-------

.. code-block:: bash

   sudo mcprack audit-verify                            # /var/log/mcprack/audit.log and rotated copies
   sudo mcprack audit-verify --log /srv/shipped/audit.log --days 30
   sudo mcprack audit-verify --strict                   # rows without a line fail too

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Hlášení
     - Význam
   * - ``DELETED``
     - Řádek logu bez záznamu: záznam byl odstraněn
   * - ``ALTERED``
     - Záznam, který se liší od svého řádku (pole jsou vyjmenována); odkaz na
       uživatele nebo server, který se vyprázdnil jejich smazáním, se nehlásí
   * - ``TAMPERED LOG``
     - Řádek s chybným MAC: log byl upraven (nebo se změnil ``SECRET_KEY`` bez
       ``SECRET_KEY_FALLBACKS``)
   * - ``REUSED ID``
     - Dvě různé události mají stejné id: záznam byl smazán a jeho id dostala
       další událost
   * - ``warning: ... no line in the log``
     - Záznam, který nikdo nezalogoval: byl vložen, nebo zapsán při vypnutém
       zrcadle (s ``--strict`` je to chyba)

Návratový kód je 1 pro první čtyři případy a 2, není-li žádný log ke kontrole.
Řádky starší než ``AUDIT_RETENTION_DAYS`` se nekontrolují, protože
``audit-archive`` tyto záznamy odstraňuje oprávněně. Po *obnovení zálohy
databáze* dostávají nové události id, o která záloha přišla, takže ``REUSED ID``
je očekávané: při obnově log zrotujte a ověřujte už nový.

Co to dokazuje
--------------

Jde o **důkaz** manipulace, ne o ochranu před ní, a má smysl jen tehdy, když
útočník nemůže přepsat i log. Journal odesílejte mimo stroj
(``systemd-journal-upload``, rsyslog ``imjournal``) nebo soubor nastavte jen pro
přidávání (``chattr +a``). Spouštějte ``audit-verify`` z cronu a upozorňujte na
nenulový návratový kód.

Jak se soubor otevírá
---------------------

Adresář s logem patří uživateli služby, zatímco nástroj pro příkazový řádek může
běžet jako root, proto se soubor otevírá bez následování symbolických odkazů,
musí být obyčejným souborem s jediným pevným odkazem, nikdy FIFO, a vlastníka a
práva mu nastavuje jen při jeho vytvoření (root ho předá vlastníkovi adresáře).
Existujícímu souboru se ``chown`` ani ``chmod`` nikdy nedělá.
