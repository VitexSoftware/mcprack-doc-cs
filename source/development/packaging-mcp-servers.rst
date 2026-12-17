Balení MCP serveru s doprovodným balíčkem
=========================================

Tuto konvenci používají MCP servery VitexSoftware: debianí balíček **stdio** MCP
serveru se při instalaci sám zaregistruje do lokálního katalogu mcpracku a při
odebrání se odregistruje, bez ručního zásahu administrátora.

Nesouvisí to s *Admin → Install* (instalací za běhu do
``/var/lib/mcprack/installs``, kterou řídí administrátor). Doprovodný balíček je
balíček vytvořený **při sestavení**, který už nainstalovanému mcpracku jen
*sděluje* informaci o binárce nainstalované přes apt.

Dva balíčky, jeden zdroj
------------------------

1. ``mcp-server-<name>`` — samotný server.
2. ``mcprack-mcp-server-<name>`` — doprovodný balíček: pouze ``postinst`` a
   ``prerm``, žádné soubory (hlášení lintianu ``empty-binary-package`` je
   potlačeno).

Sdílejí ``debian/changelog`` i verzi. Doprovodný balíček závisí na mcpracku a na
přesně stejném sestavení serveru:

.. code-block:: text

   Package: mcprack-mcp-server-<name>
   Architecture: all
   Depends:
    ${misc:Depends},
    mcprack (>= 1.6.0),
    mcp-server-<name> (= ${binary:Version}),
   Description: Registers <Thing> MCP server into mcprack catalog
    Companion package for mcp-server-<name>. Installing it registers
    the binary as an available MCP server in the local mcprack
    instance; removing it unregisters it again.

``debian/mcprack-mcp-server-<name>.lintian-overrides``:

.. code-block:: text

   mcprack-mcp-server-<name>: empty-binary-package

Pojmenování
-----------

- Balíček serveru i název položky: ``mcp-server-<name>`` (starší balíček
  ``<name>-mcp-server`` přejmenujte; pro původní název ponechte
  ``Provides``/``Replaces``/``Breaks``).
- Doprovodný balíček: ``mcprack-mcp-server-<name>``.
- Nepoužívejte název z katalogu, který už používá registrace přes HTTP proxy
  (například z Ansible role ``mcp_rack``): která poběží později, ta tiše přepíše
  druhou.

Správcovské skripty
-------------------

Oba se řídí stejným obranným vzorem: pokud mcprack chybí, neudělají nic a skončí
úspěšně.

``postinst``:

.. code-block:: sh

   #!/bin/sh
   set -e
   case "$1" in
     configure)
       if getent passwd mcprack >/dev/null 2>&1 && [ -d /usr/lib/mcprack ]; then
         su -s /bin/sh mcprack -c "cd /usr/lib/mcprack && set -a; . /etc/mcprack/env; set +a; \
           mcprack server create mcp-server-<name> \
             --label '<Label>' \
             --transport stdio \
             --command /usr/bin/mcp-server-<name> \
             --category debian \
             --enabled" || true
       fi
       ;;
   esac
   #DEBHELPER#
   exit 0

``prerm``:

.. code-block:: sh

   #!/bin/sh
   set -e
   case "$1" in
     remove|deconfigure)
       if getent passwd mcprack >/dev/null 2>&1 && [ -d /usr/lib/mcprack ]; then
         su -s /bin/sh mcprack -c "cd /usr/lib/mcprack && set -a; . /etc/mcprack/env; set +a; \
           mcprack server delete mcp-server-<name> --yes" || true
       fi
       ;;
   esac
   #DEBHELPER#
   exit 0

``server create`` je idempotentní, takže aktualizace i opakované instalace jsou
bezpečné. Do registrace nevkládejte přihlašovací údaje; zdokumentujte proměnné a
nechte administrátora, aby je nastavil v úložišti tajemství.

Požadavky na samotný server
---------------------------

Server registrovaný v mcpracku by měl:

- mluvit protokolem MCP přes **stdio** (pro samostatné použití může nabízet
  i HTTP);
- být ve výchozím stavu **jen pro čtení**, s jednou výslovnou proměnnou pro
  povolení zápisu, a prázdnou nebo nenastavenou hodnotu považovat za režim jen
  pro čtení;
- brát přihlašovací údaje z proměnných prostředí;
- na standardní výstup nevypisovat nic kromě MCP;
- nastartovat během několika sekund (mcprack čeká na ``initialize``
  ``MCP_PROXY_HANDSHAKE_TIMEOUT``, 15 s);
- v autopkgtestu projít ``mcprack server probe /usr/bin/mcp-server-<name>`` —
  příkaz skončí s kódem 0 jen po úplném handshake a ``tools/list``, což zároveň
  dokazuje, že jsou nainstalované běhové závislosti.
