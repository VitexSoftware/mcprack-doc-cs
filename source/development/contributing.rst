Jak přispět
===========

Dokumentace
-----------

Anglický originál této dokumentace je v `mcprack-doc-en
<https://github.com/VitexSoftware/mcprack-doc-en>`_, český překlad
v `mcprack-doc-cs <https://github.com/VitexSoftware/mcprack-doc-cs>`_. Upravte
soubor ``.rst`` v ``source/``, sestavte a zkontrolujte:

.. code-block:: bash

   make html
   # open build/html/index.html

Po nahrání do ``main`` se znovu sestaví web na Read the Docs a debianí balíček
``mcprack-doc``.

Pravidla: v originále angličtina, činný rod, oslovování čtenáře; reStructuredText;
u bloku kódu vždy uveďte jazyk; příklady, které lze zkopírovat a vložit;
dokumentujte jen chování, které je vydané a implementované. Viz ``AGENTS.md``.

Kód
---

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Repozitář
     - Poznámky
   * - `mcprack <https://github.com/VitexSoftware/mcprack>`_
     - Aplikace ve Flasku. Testy: ``pytest`` (asi 1500). Každá bezpečnostní
       oprava má regresní test, který bez opravy selže.
   * - `mcprack-client <https://github.com/VitexSoftware/mcprack-client>`_
     - Jen standardní knihovna
   * - ``mcprack-sync-*``
     - Tenké obálky nad ``mcprack_client.cli.run_cli``
   * - `mcprack-ansible-collection <https://github.com/VitexSoftware/mcprack-ansible-collection>`_
     - Role a moduly

Konvence důležité při úpravách mcpracku:

- Nová měnící **cesta administrace** musí být zařazena v ``mcprack/reauth.py`` a
  ``mcprack/demo.py``; dokud není, testy neprojdou.
- Nová **auditní akce** patří do ``AuditLogEntry.ACTIONS``; zpráva nesmí nikdy
  obsahovat přihlašovací údaj, argument ani tělo požadavku.
- Cesty, které vydávají dlouhodobý přihlašovací údaj, musí ve view volat
  ``reauth.needed()``.
- Nové nastavení patří do ``mcprack/config.py`` s výchozí hodnotou a do
  referenční stránky.
- Migrace musí být vratné.
