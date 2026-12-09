Proces SBOM
===========

Software bill of materials (SBOM, soupis softwarových komponent) uvádí každou
komponentu instalace s přesnou verzí. Potřebujete ho, abyste po zveřejnění
zranitelnosti rychle odpověděli „týká se nás to?“, a mohou si ho vyžádat
zákazníci nebo auditoři. Je také základem pro řešení zranitelností podle aktu
o kybernetické odolnosti (:doc:`cra`).

Formát
------

Používejte JSON ve formátu `CycloneDX <https://cyclonedx.org/>`_. Čte ho většina
skenerů zranitelností i zákaznických portálů a pro každý druh komponent
v instalaci mcpracku existuje udržovaný generátor: pro databázi debianních
balíčků (níže převod pomocí ``jq``) a pro pythonní soubory požadavků
(``cyclonedx-py``). Soubory pojmenujte ``<název>.<ekosystém>.cdx.json``, aby
mohly ležet vedle sebe.

mcprack nedodává hotový soubor SBOM. Každá komponenta instalace v Debianu je
debianní balíček, takže SBOM sestavíte z databáze balíčků na hostiteli, kde
mcprack běží. Postup opakujte po každé aktualizaci.

Co do SBOM patří
----------------

- balíček ``mcprack`` a vše, na čem závisí (knihovny Pythonu, ``gunicorn``,
  ``python3-fastmcp`` a systémové balíčky pod nimi);
- každý nainstalovaný doprovodný balíček ``mcprack-mcp-server-*`` a balíček MCP
  serveru, který s sebou stáhne (:doc:`../servers/companion-packages`);
- MCP servery, které mcprack nainstaloval sám přes ``pip``, ``npm`` nebo
  ``docker`` — nejsou to debianní balíčky a potřebují samostatný seznam (viz níže).

Krok 1: seberte debianní balíčky
--------------------------------

Zjistěte uzávěr závislostí mcpracku a nainstalovaných doprovodných balíčků,
omezený na to, co je nainstalováno:

.. code-block:: bash

   companions=$(dpkg-query -W -f='${db:Status-Abbrev} ${binary:Package}\n' \
       'mcprack-mcp-server-*' 2>/dev/null | awk '$1 == "ii" { print $2 }')

   apt-cache depends --recurse --installed --no-recommends --no-suggests \
       --no-conflicts --no-breaks --no-replaces --no-enhances \
       mcprack $companions \
     | grep -v '^[ <]' | sort -u > mcprack-closure.txt

   xargs dpkg-query -W \
       -f='${binary:Package}\t${Version}\t${Architecture}\t${source:Package}\n' \
       < mcprack-closure.txt 2>/dev/null > mcprack-packages.tsv

``mcprack-packages.tsv`` obsahuje jeden řádek na balíček: název, verzi,
architekturu a zdrojový balíček. Na zdrojový balíček odkazují bezpečnostní
oznámení Debianu.

Krok 2: převeďte do CycloneDX
-----------------------------

Většina skenerů zranitelností a zákaznických portálů čte CycloneDX JSON. Seznam
převeďte pomocí ``jq``; každá komponenta dostane package URL ``pkg:deb``:

.. code-block:: bash

   . /etc/os-release
   jq -R -s --arg distro "$ID-$VERSION_ID" --arg os "$ID" '{
     bomFormat: "CycloneDX", specVersion: "1.5", version: 1,
     metadata: {timestamp: (now | todate)},
     components: [split("\n")[] | select(length > 0) | split("\t") | {
       type: "library", name: .[0], version: .[1],
       purl: "pkg:deb/\($os)/\(.[0])@\(.[1] | @uri)?arch=\(.[2])&distro=\($distro)"
     }]
   }' mcprack-packages.tsv > mcprack-sbom.cdx.json

Krok 3: doplňte servery nainstalované mimo Debian
-------------------------------------------------

U každého serveru, který mcprack nainstaloval přes ``pip``, ``npm`` nebo
``docker``, vypíše ``mcprack server show`` metodu a verzi:

.. code-block:: bash

   sudo mcprack server list
   sudo mcprack server show my-server | grep '^installed:'

REST API vrací tytéž údaje jako ``install_method``, ``package_spec``
a ``installed_version`` (``GET /api/v1/servers``, :doc:`../reference/rest-api`).
Tyto servery do SBOM doplňte ručně s package URL ``pkg:pypi``, ``pkg:npm`` nebo
``pkg:docker``. Ponechte ``INSTALL_REQUIRE_PINNED=true`` (výchozí), aby každá
nainstalovaná verze byla přesná (:doc:`../security/policies`).

Krok 4: zkontrolujte známé zranitelnosti
----------------------------------------

Porovnejte nainstalované balíčky s bezpečnostním trackerem Debianu:

.. code-block:: bash

   sudo apt install debsecan
   debsecan --suite "$VERSION_CODENAME" --only-fixed

``--only-fixed`` vypíše zranitelnosti, pro které už existuje opravený balíček;
nainstalujte aktualizace příkazem ``apt upgrade``. Pokud používáte vlastní
skener, předejte mu ``mcprack-sbom.cdx.json``.

SBOM zdrojového kódu mcpracku
-----------------------------

Kroky výše popisují, co je nainstalováno na hostiteli. Chcete-li zjistit, na čem
závisí samotný zdrojový kód mcpracku — například než sestavíte vlastní balíček —,
spusťte generátor CycloneDX pro Python nad kopií repozitáře:

.. code-block:: bash

   pipx install cyclonedx-bom
   cd mcprack
   cyclonedx-py requirements requirements.txt --of JSON \
       -o mcprack.python.cdx.json

Pokud instalujete volitelné doplňky, opakujte to pro ``requirements-db.txt``
a ``requirements-otel.txt``. ``requirements.txt`` uvádí rozsahy verzí, ne přesné
verze, takže generátor hlásí *component has no pinned version* a výsledný SBOM
uvádí komponenty bez verzí. Pro přesný soupis použijte postup na hostiteli výše.

Pokrytí a mezery
----------------

- Projekt ke svým vydáním nepublikuje žádný soubor SBOM; vytvoříte si ho sami
  postupem na této stránce.
- SBOM zatím negeneruje žádná úloha CI.
- Pythonní soubory požadavků nemají připnuté verze, takže SBOM zdrojového kódu je
  bez verzí; SBOM hostitele je má.
- MCP servery nainstalované přes ``pip``, ``npm`` nebo ``docker`` doplňujete ručně
  (krok 3).

Uchování a obnova
-----------------

- SBOM ukládejte s datem a názvem hostitele, vedle záznamů o změnách.
- Vygenerujte ho znovu po každém ``apt upgrade``, který se dotkne balíčků
  v ``mcprack-packages.tsv``, a po registraci nebo instalaci nového MCP serveru.
- Soubor CycloneDX předejte zákazníkům nebo auditorům, kteří o něj požádají;
  obsahuje jen názvy a verze balíčků, žádnou konfiguraci ani přihlašovací údaje.
