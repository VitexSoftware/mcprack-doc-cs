Přihlašovací údaje a tajemství
==============================

Kde jsou údaje uloženy
----------------------

Server deklaruje, které proměnné prostředí potřebuje. *Běžné* hodnoty (URL
instance, region) se ukládají do databáze. *Tajné* hodnoty (tokeny, hesla) jdou
do úložiště tajemství, kterým je jedno z těchto:

Vaultwarden / Bitwarden
   Nastavte ``BW_SERVER``, ``BW_CLIENTID``, ``BW_CLIENTSECRET`` a
   ``BW_PASSWORD``. mcprack ovládá CLI ``bw`` a pro každý server vede jednu
   položku trezoru (``BW_ITEM_PREFIX``, výchozí ``MCP-``). Klíč relace se ``bw``
   předává přes prostředí, nikdy na příkazovém řádku.

Lokální šifrované úložiště
   Použije se, je-li ``BW_SERVER`` prázdný. Hodnoty se šifrují klíčem odvozeným
   ze ``SECRET_KEY``. ``SECRET_KEY_FALLBACKS`` umožňuje během rotace dál číst
   staré klíče (:doc:`../howto/rotate-secret-key`).

Ověření, které úložiště se používá:

.. code-block:: bash

   sudo mcprack secret backend

Nastavení tajemství
-------------------

.. code-block:: bash

   sudo mcprack secret set zabbix ZABBIX_TOKEN      # zeptá se na hodnotu
   sudo mcprack secret list zabbix                  # které klíče mají hodnotu
   sudo mcprack secret unset zabbix ZABBIX_TOKEN

Dohledání při požadavku
-----------------------

Přihlašovací údaje se dohledávají při příchodu požadavku, ne při registraci
serveru: nejprve sdílené hodnoty administrátora, přes ně vlastní hodnoty
uživatele. Výsledek se předá procesu uživatele (jako jeho prostředí), nebo se
vloží do ověřovací hlavičky předávaného požadavku. Klientovi se nikdy nevrací.

Co dědí spuštěný proces
-----------------------

Proces uživatele dostane jen ``PATH``, ``LANG``/``LC_*``, ``HOME``, ``TZ``,
nastavení proxy a CA svazku a dohledané údaje svého serveru. Vlastní nastavení
mcpracku — ``SECRET_KEY``, ``BW_*``, ``LDAP_*``, ``SMTP_*``, URL databáze — se
nikdy nepředávají. Neškodné názvy lze přidat přes ``MCP_CHILD_ENV_ALLOW``.
Dohledané údaje jsou uloženy v ``/run/mcprack`` (tmpfs, ``0600``) a po zastavení
procesu se smažou.

Co vidí administrátoři
----------------------

Zobrazení tajemství serveru v čitelné podobě (``reveal_secrets``, editační
formulář) i čtení vlastních hodnot jiného uživatele se zapisuje do auditu
s uvedením administrátora a serveru, nikdy hodnot.
