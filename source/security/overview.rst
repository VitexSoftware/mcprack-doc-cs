Přehled zabezpečení
===================

mcprack stojí mezi AI klienty a systémy, které drží skutečné přihlašovací údaje,
a spouští cizí programy. Tato kapitola popisuje, co s tím dělá a co musíte
nastavit vy.

Model hrozeb
------------

.. list-table::
   :header-rows: 1
   :widths: 28 72

   * - Kdo
     - Co mcprack dělá
   * - Internet
     - Předřazené TLS, virtual host s výchozím zákazem, zabezpečené cookies,
       ochrana proti CSRF, omezování přihlášení, přísná kontrola hostitele
       (``PUBLIC_BASE_URL``)
   * - Uživatel s heslem
     - Oprávnění po uživatelích, procesy po uživatelích, vyčištěné prostředí,
       přihlašovací údaje dohledávané na serveru, přepisování hodnot omezené
       politikou
   * - Ukradená relace nebo heslo
     - Dvoufaktorové ověření, zneplatnění relací na straně serveru, nové
       potvrzení hesla a kódu před nebezpečnými akcemi
   * - Kompromitovaný administrátor
     - Politiky příkazů a URL, auditní záznamy uvádějící příkaz, zrcadlo auditu
       podepsané HMAC mimo databázi
   * - Škodlivý nebo rozbitý MCP server
     - Seznam povolených hlaviček požadavků a odpovědí, limity velikosti, žádný
       přístup k vlastním tajemstvím mcpracku, zatříděná selhání při startu

Co nedělá
---------

- MCP server je program běžící pod uživatelem služby. mcprack ho neizoluje nad
  rámec jednotky systemd a vyčištěného prostředí: servery nemají vlastního
  uživatele ani kontejner. Instalujte jen servery, kterým důvěřujete.
- Loopback porty procesů ``fastmcp`` jednotlivých uživatelů jsou předvídatelné a
  bez ověřování; na stroji s mcprackem nepouštějte nedůvěryhodné lokální
  uživatele.
- Zrcadlo auditu manipulaci *zviditelní*, ale nezabrání jí
  (:doc:`audit-mirror`).

Kam dál
-------

.. list-table::
   :widths: 30 70

   * - :doc:`authentication`
     - Lokální účty, LDAP, relace, omezování přihlášení, obnova hesla
   * - :doc:`two-factor`
     - TOTP, záložní kódy, kdo ho musí mít, jak obnovit přístup
   * - :doc:`reauthentication`
     - Nové zadání hesla před nebezpečnými akcemi
   * - :doc:`policies`
     - Umístění příkazů, cíle URL, přepisované hodnoty, instalátor
   * - :doc:`audit-mirror`
     - ``flask audit-verify`` a odesílání logu jinam
   * - :doc:`internet-checklist`
     - Seznam, který projít před vystavením instance do internetu
