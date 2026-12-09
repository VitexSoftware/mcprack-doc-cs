Kredence a tajné klíče
======================

Kde se kredence ukládají
------------------------

Server vyhlašuje, jaké proměnné prostředí potřebuje. *Prosté* hodnoty (adresa URL, oblast) se ukládají do databáze. *Tajné* hodnoty (tokeny, hesla) se ukládají do tajného skladu, který může být jeden z:
instance URL, a region) are stored in the database. *Secret* values (tokens,
passwords) go to the secret store, which is one of:

Vaultwarden / Bitwarden
   Set ``BW_SERVER``, ``BW_CLIENTID``, ``BW_CLIENTSECRET`` and ``BW_PASSWORD``.
   mcprack drives the ``bw`` CLI and keeps one vault item per server
   (``BW_ITEM_PREFIX``, default ``MCP-``). The session key is passed to ``bw``
   through the environment, never on its command line.

Rozlišení při příchodu požadavku
Kredence se rozlišují při příchodu požadavku, nikoliv při zaregistrovaní serveru: první hodnoty sdílené správcem, poté vlastní přepsatky uživatele na vrchol. Výsledek je přidán do prostředí jednotlivého uživatele (procesu) nebo do hlavičky požadavku přepnutého požadavku. Nikdy se nedá vrátit na klienta.
Co dostane spuštěný proces
Jednotlivý proces uživatele získá pouze ``PATH``, ``LANG``/``LC_*``, ``HOME``, ``TZ``, nastavení proxy a certifikátu CA, plus vyřešené kredence svého vlastního serveru. Vlastní nastavení mcpracku – ``SECRET_KEY``, ``BW_*``, ``LDAP_*``, ``SMTP_*``, adresa URL databáze – nikdy nedojde na rozdíl od toho, že mohou být přidány neškodné názvy pomocí ``MCP_CHILD_ENV_ALLOW``. Rozlišené kredence se nacházejí v ``/run/mcprack`` (tmpfs, ``0600``) a odstraňují se, když je proces zastaven.

Vystavení správcům

.. code-block:: bash

   sudo mcprack secret backend

Návrat serverových tajných klíčů v jasné formě (``reveal_secrets``, editní formulář) a návrat hodnot přepsatků jiného uživatele jsou zaznamenány v auditovém záznamu spolu s administrátorem a serverem, nikdy nejsou hodnoty zobrazeny.
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

.. code-block:: bash

   sudo mcprack secret set zabbix ZABBIX_TOKEN      # prompts for the value
   sudo mcprack secret list zabbix                  # which keys have a value
   sudo mcprack secret unset zabbix ZABBIX_TOKEN

Resolution at request time
--------------------------

Credentials are resolved when a request arrives, not when the server is
registered: the administrator's shared values first, then the user's own override
on top. The result goes to the per-user process (as its environment) or into the
authentication header of a relayed request. It is never returned to the client.

What a started process inherits
-------------------------------

A per-user process receives only ``PATH``, ``LANG``/``LC_*``, ``HOME``, ``TZ``,
proxy and CA bundle settings, plus the resolved credentials of its own server.
mcprack's own settings — ``SECRET_KEY``, ``BW_*``, ``LDAP_*``, ``SMTP_*``, the
database URL — are never passed on. Add harmless names with
``MCP_CHILD_ENV_ALLOW``. The resolved credentials live in ``/run/mcprack`` (tmpfs,
``0600``) and are removed when the process is stopped.

Exposure to administrators
--------------------------

Reading a server's secrets back in clear text (``reveal_secrets``, the edit form)
and reading another user's override values are recorded in the audit trail with
the administrator and the server, never the values.
