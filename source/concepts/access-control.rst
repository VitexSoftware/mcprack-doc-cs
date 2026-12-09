Ovládání přístupu
=================

Servery, oprávnění a výběry
---------------------------

Tři samostatné věci rozhodují o tom, co vidí uživatel:

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Concept
     - Meaning
   * - Enabled
     - Administrator-level switch of a server. A disabled server cannot be
       selected or reached; its information card remains visible to signed-in
       users.
   * - Permission
     - Whether a user *may* use a server (an allow or deny row per user and
       server).
   * - Selection
     - The servers a user *chose* to include in their aggregate endpoint.

Souborůvky
*Soubor konfiguračního šablonu* spojuje oprávnění a předselektované servery (například "tým podpory"). Aplikace šablonu uživateli nahrazí jeho oprávnění a výběry šablonou; individuální připojovací údaje zůstávají nezměněny. Šablony nejsou živé odkazy; upravit jednu nezmění uživatele, kterým byl aplikován.
Individuální přepisové přepisové
Server může umožnit uživatelům přepisovat individuální hodnoty prostředníku (například osobní token API). Pravidla chrání sdílené připojovací údaje:
Uživatel může nastavit jen názvy, které server deklaruje, a názvy, které vypadají jako připojovací údaje — poslední slovo končí na ``TOKEN``, ``SECRET``, ``PASSWORD``, ``KEY``, ``PAT``, ``AUTH``, ``COOKIE`` nebo podobně. Názvy, které změní chování procesu (``PATH``, ``LD_*``, ``NODE_OPTIONS``, ``PYTHON*``, nastavení proxy a certifikátů ...) jsou vždy odmítnuty.

Requesting access
-----------------

Pokud uživatel převede *hodnotu koncového bodu* (název končící na ``_URL``, ``_HOST``, ``_INSTANCE``, ``_ENDPOINT``), šifrované připojovací údaje správce nebudou přenášeny s ním; místo toho se použijí vlastní připojovací údaje uživatele.
Administrátoři
Administrátoři mohou používat administrativní oblast a administrativní API REST. Nutí se použít druhý faktor (:doc:`../security/two-factor`) a musí znovu potvrdit heslo před provedením nebezpečných operací (:doc:`../security/reauthentication`).
Pro přístup k katalogu MCP lze administrátorům každý **zapnutý** server použít bez explicitního povolení řádku - server zaregistrovaný po jejich ACL byl by jinak nepřístupný, protože administrátoři nemohou podávat žádosti o přístup. Explicitní **záměr** řádek je stále platný. Neadministrátoři si zachovávají pravidla výše.
request can be submitted again later.

Templates
---------

A *configuration template* bundles permissions and pre-selected servers (for
example "support team"). Applying a template to a user replaces their permissions
and selection with the template's; individual credential overrides are kept.
Templates are not live links — editing one does not change users it was applied
to.

.. code-block:: bash

   sudo mcprack template create support --label "Support team"
   sudo mcprack template set-servers support --allow zabbix --allow redmine --select zabbix
   sudo mcprack template apply support alice

Per-user overrides
------------------

A server can allow users to override individual environment values (for example a
personal API token). Rules that protect the shared credentials:

- A user may set only the names the server declares, plus names that look like a
  credential — whose last word is ``TOKEN``, ``SECRET``, ``PASSWORD``, ``KEY``,
  ``PAT``, ``AUTH``, ``COOKIE`` or similar. Names
  that change how a process behaves (``PATH``, ``LD_*``, ``NODE_OPTIONS``,
  ``PYTHON*``, proxy and CA settings ...) are always refused.
  ``OVERRIDE_UNDECLARED_KEYS=any`` allows other free-form names; the refusal list
  still applies.
- If a user re-points an *endpoint* value (a name ending ``_URL``, ``_HOST``,
  ``_INSTANCE``, ``_ENDPOINT``), the administrator's shared secrets are **not**
  passed along with it: the user's own credentials are used instead.

Administrators
--------------

Administrators can use the admin area and the admin REST API. They need a second
factor (:doc:`../security/two-factor`) and must confirm the password again before
the most dangerous actions (:doc:`../security/reauthentication`).

For MCP catalog access, an administrator may use every **enabled** server without
an explicit allow row — a server registered after their ACL was written would
otherwise be unreachable, because administrators cannot submit access requests.
An explicit **deny** row still wins. Non-administrators keep the rules above.
