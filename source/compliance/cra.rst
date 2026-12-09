Poznámky k rozsahu CRA
======================

Akt o kybernetické odolnosti (nařízení (EU) 2024/2847, Cyber Resilience Act,
CRA) stanoví bezpečnostní požadavky na produkty s digitálními prvky uváděné na
trh EU. Tyto poznámky vysvětlují, jak se týká mcpracku.

.. warning::

   Tato stránka shrnuje fakta důležitá pro posouzení působnosti CRA. **Nejde
   o právní posouzení.** Zda vaše použití mcpracku spadá do působnosti CRA a jaké
   povinnosti z toho plynou, si ověřte se svým právníkem s ohledem na pokyny
   Evropské komise.

Klíčová data
------------

.. list-table::
   :widths: 25 75

   * - 10. prosince 2024
     - CRA vstoupil v platnost.
   * - 11. září 2026
     - Výrobci musí hlásit aktivně zneužívané zranitelnosti a závažné incidenty
       (čl. 14).
   * - 11. prosince 2027
     - Použijí se všechny ostatní povinnosti včetně základních požadavků
       a označení CE.

Co je mcprack
-------------

mcprack je svobodný software s otevřeným zdrojovým kódem pod licencí MIT. Projekt
zveřejňuje zdrojový kód na GitHubu a debianní balíčky ve vlastním repozitáři
zdarma. Svobodný software s otevřeným zdrojovým kódem vyvíjený nebo dodávaný mimo
obchodní činnost se ve smyslu CRA neuvádí na trh (body odůvodnění 18 a 19),
takže povinnosti výrobce se na samotný projekt nevztahují.

Zpeněžení a hostované instance
------------------------------

Zda je software dodáván „v rámci obchodní činnosti“, nezávisí jen na jeho
licenci. Zpoplatnění samotného softwaru, produktu, který ho obsahuje, nebo služeb
s ním spojených může dodávku mcpracku do působnosti CRA přivést, i když kód
zůstává zdarma. O takových případech rozhodují pokyny Evropské komise k tomu, jak
tento test použít na svobodný a otevřený software; tato stránka nevyvozuje závěr
pro žádnou konkrétní nabídku, včetně placené podpory nebo hostingu, ať je nabízí
VitexSoftware, nebo kdokoli jiný.

Pokud na mcpracku stavíte takovou nabídku, posuďte ji podle jejích vlastních
okolností se svým právníkem.

Kdo nese povinnosti
-------------------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Vaše situace
     - Co z toho plyne
   * - Provozujete mcprack pro vlastní organizaci
     - Software používáte; nejste výrobce. CRA vám nové povinnosti nepřidává, ale
       NIS2 (v Česku zákon o kybernetické bezpečnosti) nebo vaše bezpečnostní
       politika mohou vyžadovat správu záplat a SBOM (:doc:`sbom`).
   * - Prodáváte produkt nebo zařízení, které mcprack obsahuje, nebo za něj
       účtujete
     - Jste výrobcem tohoto produktu. Musíte posoudit jeho rizika, řešit jeho
       zranitelnosti, hlásit podle čl. 14 a podporovat ho po dobu podpory.
       mcprack je jednou z vašich komponent: postupujte s náležitou péčí
       (čl. 13 odst. 5) a udržujte ho aktuální.
   * - Nabízíte mcprack jen jako hostovanou službu (SaaS)
     - Řešení pro dálkové zpracování dat spadají pod CRA jen jako součást
       produktu. Čistě hostovanou službu obvykle pokrývá NIS2.
   * - V katalogu jen registrujete MCP servery
     - Každý MCP server a doprovodný balíček je samostatná komponenta s vlastním
       správcem. Uveďte je v SBOM a sledujte jejich aktualizace.

Co projekt poskytuje
--------------------

Tyto skutečnosti pomohou výrobci, který mcprack integruje, s náležitou péčí:

- **Bezpečnostní aktualizace** — opravy vycházejí jako nové debianní balíčky
  v repozitáři VitexSoftware a instalujete je příkazem ``apt upgrade``. Changelog
  balíčku (``/usr/share/doc/mcprack/changelog.Debian.gz``) uvádí každou změnu.
- **Soupis komponent** — každá závislost je debianní balíček, takže SBOM
  získáte z databáze balíčků (:doc:`sbom`).
- **Bezpečné výchozí nastavení** — dvoufaktorové ověření pro administrátory,
  omezení pokusů o přihlášení, politika příkazů a URL, instalace s pevnými
  verzemi a auditní záznam, u kterého se pozná manipulace
  (:doc:`../security/overview`).
- **Bezpečnostní dokumentace** — :doc:`../security/internet-checklist` popisuje
  konfiguraci instance dostupné z internetu.
- **Logování pro řešení incidentů** — auditní záznam a jeho podepsané zrcadlo
  ukážou, kterých účtů a serverů se incident týkal (:doc:`../concepts/audit`,
  :doc:`../security/audit-mirror`).

Vztah k SBOM
------------

Zranitelnost v komponentě, o které nevíte, že ji dodáváte, nemůžete nahlásit ani
opravit. Aktuální SBOM (:doc:`sbom`) je proto výchozím bodem pro oznamovací
povinnost podle čl. 14 i pro požadavky na řešení zranitelností a vyplatí se ho
vést bez ohledu na to, zda se na vás CRA vztahuje.

Nahlášení zranitelnosti
-----------------------

Podezření na zranitelnost v mcpracku nahlaste neveřejně kontaktu projektu
uvedenému v ``/usr/share/doc/mcprack/copyright``, ne ve veřejném issue. Uveďte
verzi (``dpkg-query -W mcprack``), postup reprodukce a očekávaný dopad.
Zranitelnosti v registrovaném MCP serveru patří projektu daného serveru.

Pokud jste výrobcem podle CRA a zranitelnost v mcpracku je ve vašem produktu
aktivně zneužívána, platí vaše vlastní ohlašovací povinnost podle čl. 14; zároveň
musíte informovat projekt (čl. 13 odst. 6).
