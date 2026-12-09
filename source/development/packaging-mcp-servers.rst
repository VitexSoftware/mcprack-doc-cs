Systémový balíček MCP serveru s doprovodným programem
=====================================================

Tato konvence je používána serverem MCP od VitexSoftware, aby se balíček pro MCP server stdio registroval v místním katalogu mcprack při instalaci a registroval při odinstalaci bez nutnosti ručního kroku administrátora.
Tento postup není přímo spojen s *Správa → Instalace* (instalace prováděná v runtime a spravována administrátorem do adresáře ``/var/lib/mcprack/installs``). Doprovodný balíček je balíček *compile-time* se slouží jen k informování už vytvořeného mcprack o bináři, který byl nainstalován pomocí aptu.
Dva balíčky, jeden zdroj

``mcp-server-<name>`` – sám server.
``mcprack-mcp-server-<name>`` – doprovodný balíček: pouze soubory ``postinst`` a ``prerm``, žádné soubory (pravidla lintianu ``empty-binary-package`` se přepíše).
Oba sdílí soubor ``debian/changelog`` a verzi. Doprovodný balíček závisí na mcprack a na konkrétní verzi serveru:

``debian/mcprack-mcp-server-<name>.lintian-overrides``:
-------------------------------------------------------

1. ``mcp-server-<name>`` — the server itself.
2. ``mcprack-mcp-server-<name>`` — the companion: only a ``postinst`` and ``prerm``;
   no files (lintian's ``empty-binary-package`` is overridden).

Neopakujte jméno katalogu, které již HTTP-proxy registrace (například z roli Ansible ``debian/changelog``) používá: ten, který byl poslední spuštěný, přepíše neoprávněně druhý.
Skripty pro správu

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

Oba následují jednu defenzivní strategii: proveděte nic, úspěšně, pokud je mcprack chybějící.

.. code-block:: text

   mcprack-mcp-server-<name>: empty-binary-package

``postinst``:
-------------

- Server package and entry name: ``mcp-server-<name>`` (rename an older
  ``<name>-mcp-server`` package; keep ``Provides``/``Replaces``/``Breaks`` for the old
  name).
- Server, který je registrován v mcprack by měl:
- Do not reuse a catalog name that an HTTP-proxy registration (for example from the
  ``mcp_rack`` Ansible role) already uses: whichever runs last silently overwrites
  the other.

vytisknout jen MCP na standardní výstup;
----------------------------------------

spustit v řádečkách (mcprack čeká ``MCP_PROXY_HANDSHAKE_TIMEOUT``, 15 s, na ``initialize``);

provést ``mcprack server probe /usr/bin/mcp-server-<name>`` v autopkgtestu – ukončuje se 0 pouze po plném handshake a provedení ``tools/list``, což dále dokazuje, že jsou správně nainstalovány závislosti runtime.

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

``server create`` is idempotent, so upgrades and re-installs are safe. Do not put
credentials into the registration; document the variables and let the administrator
set them in the secret store.

Requirements on the server itself
---------------------------------

A server that is registered in mcprack should:

- speak MCP over **stdio** (and may offer HTTP for stand-alone use);
- be **read-only by default**, with one explicit variable to allow writes, and treat
  an empty or unset value as read-only;
- take its credentials from environment variables;
- print nothing but MCP on standard output;
- start in a few seconds (mcprack waits ``MCP_PROXY_HANDSHAKE_TIMEOUT``, 15 s, for
  ``initialize``);
- pass ``mcprack server probe /usr/bin/mcp-server-<name>`` in an autopkgtest — it
  exits 0 only after a complete handshake and a ``tools/list``, which also proves the
  runtime dependencies are installed.
