Trénovací režim (platba daty)
=============================

Administrátor může vybraným uživatelům nabídnout používání **lokálních**
jazykových modelů bez účtování: místo peněz uživatel souhlasí, že se jeho
prompty a odpovědi modelu uloží a použijí k trénování jazykových modelů. Režim
je potřeba zapnout v konfiguraci, povolit konkrétnímu uživateli a ten s ním
musí sám souhlasit.

Zapnutí (administrátor)
-----------------------

1. V ``/etc/mcprack/env`` nastavte ``TRAINING_MODE_ENABLED=true`` a restartujte
   mcprack.
2. V **Admin → Uživatelé** u uživatele zaškrtněte *Může platit daty*, nebo
   spusťte ``mcprack training grant <uživatel>``.

``mcprack training revoke <uživatel>`` možnost odebere a zruší i souhlas.

Souhlas (uživatel)
------------------

Na stránce **Trénovací režim** (``/account/training``) si přečtěte podmínky,
zaškrtněte souhlas a potvrďte tlačítkem *Souhlasím*. Souhlas lze udělit jen
z přihlášeného prohlížeče nebo přes REST API v relaci prohlížeče.

Co se sbírá a neúčtuje
----------------------

Ukládají se volání lokálních modelů přes LLM bránu (``/llm/v1``) a webový chat:
zprávy (včetně volání nástrojů a jejich výsledků, které mohou obsahovat data
z vašich MCP serverů) a odpovědi. Přihlašovací hlavičky a klíče poskytovatelů se
neukládají.

Nesbírají se a účtují se jako obvykle volání externích poskytovatelů
(OpenRouter) a embeddingy.

.. warning::

   Neposílejte hesla, osobní údaje jiných lidí ani nic, co nesmíte sdílet.

Odvolání a smazání
------------------

Souhlas lze kdykoli odvolat, sběr se tím ihned zastaví. Tlačítkem *Odvolat
a smazat moje data* nebo *Smazat moje shromážděná data* odstraníte i to, co už
bylo uloženo. Administrátor může data uživatele smazat na jeho formuláři.
Po změně verze podmínek je potřeba souhlasit znovu.

Konfigurace
-----------

.. list-table::
   :header-rows: 1
   :widths: 40 15 45

   * - Proměnná
     - Výchozí
     - Význam
   * - ``TRAINING_MODE_ENABLED``
     - ``false``
     - Zapne celou funkci.
   * - ``TRAINING_CONSENT_VERSION``
     - ``1``
     - Verze podmínek. Změnou zaniknou dosavadní souhlasy.
   * - ``TRAINING_SAMPLE_MAX_BYTES``
     - ``2097152``
     - Největší uložená velikost jednoho vzorku; delší obsah se zkrátí nebo vynechá.
   * - ``TRAINING_SAMPLE_RETENTION_DAYS``
     - ``0``
     - Starší vzorky smaže ``mcprack chat-cleanup``; ``0`` je ponechá.

Export
------

``mcprack training export [--since RRRR-MM-DD] [--output SOUBOR]`` vypíše vzorky
ve formátu JSON Lines bez jména a ID uživatele. Export se zapisuje do auditu.
Obsah zpráv anonymizovaný není, zacházejte s ním jako s důvěrným.
