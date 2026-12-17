Doprovodné balíčky
==================

Doprovodný balíček je balíček Debianu s názvem ``mcprack-mcp-server-<name>``
sestavený ze stejných zdrojů jako ``mcp-server-<name>``. Neobsahuje žádné
soubory. Jeho instalační skripty komunikují s mcprackem:

``postinst``
   Zaregistruje server v místním katalogu jako uživatel ``mcprack``:

   .. code-block:: bash

      mcprack server create mcp-server-<name> \
          --label '<Label>' \
          --transport stdio \
          --command /usr/bin/mcp-server-<name> \
          --category debian \
          --enabled

``prerm`` (při ``remove`` a ``deconfigure``)
   Registraci zruší:

   .. code-block:: bash

      mcprack server delete mcp-server-<name> --yes

Není-li na stroji mcprack nainstalován, obě úspěšně neudělají nic, takže
doprovodný balíček nikdy nezablokuje instalaci ani odebrání na stroji, kde
mcprack neběží.

Závislosti
----------

.. code-block:: text

   Depends: mcprack (>= 1.6.0), mcp-server-<name> (= ${binary:Version})

Závislost na přesné verzi zajistí, že apt instaluje a aktualizuje oba balíčky
společně. Všechny doprovodné balíčky v této dokumentaci vyžadují mcprack 1.6.0
nebo novější a mají stejnou verzi jako server.

Co dostanete a co ještě uděláte sami
------------------------------------

.. list-table::
   :widths: 50 50

   * - **Automaticky**
     - **Ručně**
   * - Položka v katalogu s názvem ``mcp-server-<name>``, kategorie *debian*,
       zapnutá
     - Nastavit přihlašovací údaje serveru (:doc:`../concepts/credentials`)
   * - Odstranění položky při odinstalaci
     - Udělit uživatelům přístup, aby si ji mohli vybrat
       (:doc:`../howto/grant-access`)
   * -
     - Ověřit, že se spustí: ``sudo mcprack server test mcp-server-<name>``

Pokud položku upravíte ručně (další hodnoty ``--set-env``, jiný popisek),
pozdější aktualizace doprovodného balíčku spustí ``server create`` znovu a
aktualizuje tutéž položku; přihlašovací údaje ukládejte do úložiště tajemství, ne
do registrace.

Volby příkazového řádku, které balíčky používají
------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Volba
     - Význam
   * - ``--transport stdio``
     - Server mluví MCP přes standardní vstup a výstup; mcprack ho spouští pro
       každého uživatele zvlášť
   * - ``--command``
     - Absolutní cesta k nainstalovanému programu
   * - ``--category debian``
     - Seskupuje tyto položky v katalogu
   * - ``--set-env KEY=VALUE``
     - Netajná hodnota prostředí (vyžaduje mcprack 1.5.4 nebo novější)

Příkaz musí projít také politikou příkazů mcpracku (:doc:`../security/policies`);
``/usr/bin/...`` projde vždy.
