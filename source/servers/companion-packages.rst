Odkazová balíčky
================

Balíček odkazový je Debian balíček s názvem ``mcprack-mcp-server-<name>`` sestavený z téhož zdroje jako ``mcp-server-<name>``. Balíček neobsahuje žádné soubory. Jeho skripty pro správu se spojují s mcprack:
from the same source as ``mcp-server-<name>``. It ships no files. Its maintainer
scripts talk to mcprack:

``prerm`` (na ``remove`` a ``deconfigure``)
   Deregistruje ho:

   .. code-block:: bash

      mcprack server create mcp-server-<name> \
          --label '<Label>' \
          --transport stdio \
          --command /usr/bin/mcp-server-<name> \
          --category debian \
          --enabled

Obě skripty nic neudělají - úspěšně - v případě, že na hostitelském počítači mcprack není nainstalován, takže odkazový balíček nikdy nezablokuje instalaci nebo odinstalaci počítače, na kterém běží mcprack.
Závislosti

   .. code-block:: bash

      mcprack server delete mcp-server-<name> --yes

Tato závislost verze zřetězuje sestavení a aktualizaci pár společně. Všechny odkazové balíčky v této dokumentaci vyžadují mcprack 1.6.0 nebo novější a sdílejí s ním svou verzi.
Co získáte, a co zvlášť děláte
- **Automaticky**

**Ručně**
---------

.. code-block:: text

   Depends: mcprack (>= 1.6.0), mcp-server-<name> (= ${binary:Version})

The exact-version dependency makes apt install and upgrade the pair together. All
companions in this documentation require mcprack 1.6.0 or newer and share their
version with the server.

Udělení přístupu a povolení volby (:doc:`../howto/grant-access`)
----------------------------------------------------------------

.. list-table::
   :widths: 50 50

   * - **Automatic**
     - **Manual**
   * - A catalog entry named ``mcp-server-<name>``, category *debian*, enabled
     - Set the server's credentials (:doc:`../concepts/credentials`)
   * - Removal of the entry on uninstall
     - Grant users access and let them select it (:doc:`../howto/grant-access`)
   * -
     - Check that it starts: ``sudo mcprack server test mcp-server-<name>``

If you change the entry by hand (extra ``--set-env`` values, another label) a later
upgrade of the companion runs ``server create`` again, which updates the same
entry; keep your credentials in the secret store, not in the registration.

Skupiny těchto záznamů v katalogu
---------------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Option
     - Meaning
   * - ``--transport stdio``
     - The server speaks MCP over standard input/output; mcprack runs it per user
   * - ``--command``
     - Absolute path of the installed binary
   * - ``--category debian``
     - Groups these entries in the catalog
   * - ``--set-env KEY=VALUE``
     - A non-secret environment value (needs mcprack 1.5.4 or newer)

The command must also pass mcprack's command policy (:doc:`../security/policies`);
``/usr/bin/...`` always does.
