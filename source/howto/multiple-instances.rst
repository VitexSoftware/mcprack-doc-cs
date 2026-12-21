Více instancí jednoho serveru
=============================

Někdy potřebujete tentýž MCP server dvakrát s jinou konfigurací, například
e-mailový server pro ``sales@`` a druhý pro ``finance@``.

Vytvoření instance
------------------

#. Otevřete stránku serveru z nabídky *MCP servery*.
#. V části *Další instance pro vás* zadejte krátký název (1–12 znaků: a–z,
   0–9 a ``_``), případně popisek, a zvolte *Vytvořit instanci*.
#. Vyplňte osobní konfiguraci nové instance.

Krátký název se stane součástí názvů nástrojů, například
``email_finance__search``. Své instance vidíte jen vy. Adresu a výchozí
hodnoty přebírají z původního serveru a přestanou fungovat, když k němu
ztratíte přístup. Smazáním instance se odstraní i její konfigurace a tajné
údaje.

Server musí dovolovat uživatelské přepsání konfigurace. Jeden uživatel může
mít nejvýše deset instancí jednoho serveru.

Logo služby a ikona balíčku
---------------------------

Přehledy serverů ukazují logo služby, ke které se server připojuje, například
AbraFlexi. Na stránce serveru je navíc malý odznak s ikonou debianího balíčku.
Server bez loga služby ukazuje ikonu balíčku.

Vlastní ikony
-------------

V části *Vaše ikona* na stránce serveru nahrajte soubor PNG, JPEG, GIF, WebP
nebo SVG do 256 KB. Výchozí ikonu nahradí jen pro vás.

Pomocí AI agenta
----------------

:doc:`Správcovský MCP server <manage-with-ai-agent>` nabízí
``mcprack_create_instance``, ``mcprack_list_instances``,
``mcprack_update_instance``, ``mcprack_delete_instance``,
``mcprack_set_server_icon`` a ``mcprack_reset_server_icon``. Novou instanci
nastavíte pomocí ``mcprack_set_configuration``.
