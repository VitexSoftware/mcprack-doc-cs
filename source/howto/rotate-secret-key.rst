Rotace SECRET_KEY
=================

``SECRET_KEY`` podepisuje relace, tokeny cest relé a odkazy pro obnovu hesla,
slouží jako klíč místního úložiště tajemství a ověřuje auditní zrcadlo. mcprack
odmítne nastartovat s chybějícím klíčem, se zástupným klíčem (``change-me``,
``dev-...``), s krátkým klíčem (méně než 32 znaků) nebo s klíčem s malou
rozmanitostí znaků.

Naivní výměna klíče by odhlásila všechny uživatele, zneplatnila každou konfiguraci
klienta a znečitelnila místní úložiště tajemství. Starý klíč proto ponechte jako
*záložní* (fallback):

1. Vygenerujte nový klíč:

   .. code-block:: bash

      python3 -c "import secrets; print(secrets.token_hex(32))"

2. Upravte ``/etc/mcprack/env``:

   .. code-block:: bash

      SECRET_KEY=<new key>
      SECRET_KEY_FALLBACKS=<old key>

   Starých klíčů můžete uvést více, oddělte je čárkou; každý musí být stejně silný
   jako ``SECRET_KEY``.

3. ``sudo systemctl restart mcprack``.

Vše podepsané nebo zašifrované starým klíčem se nadále ověřuje, respektive
dešifruje; nový materiál používá nový klíč. Záložní klíč odstraňte, až nezůstane
nic, co by bylo jím podepsáno: cookie relací vyprší po ``SESSION_LIFETIME_SECONDS``
(8 hodin), tokeny cest po ``PROXY_TOKEN_MAX_AGE_SECONDS`` a řádky auditního zrcadla
zůstanou ověřitelné tak dlouho, dokud je záložní klíč uveden.

.. note::

   Místně šifrovaná tajemství se znovu zašifrují až při dalším uložení. Záložní
   klíč ponechte, dokud je neuložíte znovu nebo nepřesunete do Vaultwardenu.
