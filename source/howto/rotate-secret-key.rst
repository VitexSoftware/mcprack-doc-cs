Záhrady tajného klíče
=====================

``SECRET_KEY`` zabezpečuje reléové cesty, odkazy na reset hesla a reléové cesty, klíčuje místní úlohový klíčový úlohový úlohový klíč a ověřuje zrcadlo auditu. mcprack nereaguje na zahájení s chybějícím, placeholderem (``change-me``, ``dev-...``), krátkým (méně než 32 znaků) nebo nízkou různorodostí klíčem.
Záhrady klíče přesněji by odstranily všechny uživatele, zničily každou konfiguraci klienta a udělaly úlohový klíčový úlohový nečitelným. Udržte starý klíč jako *padák*:
Vytvořte nový klíč:
Upravte `/etc/mcprack/env`:

Rotating it naively would sign everybody out, break every client configuration and
make the local secret store unreadable. Keep the old key as a *fallback*:

1. Všechno, co bylo s starým klíčem podepsáno nebo šifrované, je stále ověřované nebo odšifrované; nové materiály používají nový klíč. Odstraněte padák, když žádné materiály podepsané tímto klíčem zbyly: reléové cesty vypršejí po `SESSION_LIFETIME_SECONDS` (8 hodin), path tokens po `PROXY_TOKEN_MAX_AGE_SECONDS` a zrcadla zůstávají ověřitelná tak dlouho, až je padák zahrnut.

   .. code-block:: bash

      python3 -c "import secrets; print(secrets.token_hex(32))"

2.    Místně šifrované tajemství jsou znovu šifrovány jen tehdy, když je uloženo znovu. Udržte padák, dokud je znovu uloženo, nebo se přesunete do Vaultwarden.

   .. code-block:: bash

      SECRET_KEY=<new key>
      SECRET_KEY_FALLBACKS=<old key>

   Several old keys are comma separated; each must be as strong as a ``SECRET_KEY``.

3. ``sudo systemctl restart mcprack``.

Everything signed or encrypted with an old key still verifies or decrypts; new
material uses the new key. Remove a fallback when nothing signed with it is left:
session cookies expire after ``SESSION_LIFETIME_SECONDS`` (8 hours), path tokens
after ``PROXY_TOKEN_MAX_AGE_SECONDS``, and the audit mirror lines stay verifiable
for as long as the fallback is listed.

.. note::

   The locally encrypted secrets are re-encrypted only when they are saved again.
   Keep the fallback until you have re-saved them, or moved to Vaultwarden.
