# Dokumentace mcprack

![Dokumentace mcprack](mcprack-doc-cs.svg)
![Balíčkování: deb](https://img.shields.io/badge/packaging-.deb-red?logo=debian&logoColor=white)

Česká dokumentace pro [mcprack](https://github.com/VitexSoftware/mcprack) — MCP a LLM brána, katalog a portál pro konfiguraci klientů serverů MCP (Model Context Protocol) — a pro související projekty: nástroje pro synchronizaci klientů, kolekci Ansible a servery MCP dodávané s doprovodným balíčkem mcprack.

## Obsah

- **Začínáme** — co je mcprack, rychlý start, instalace a aktualizace
- **Základní koncepty** — architektura, relay a tokeny, řízení přístupu, přihlašovací údaje, audit
- **Návody** — registrace serverů, udělení přístupu, připojení Claude Code a dalších klientů, OAuth, ověření konfigurace, rotace klíčů, monitoring
- **Zabezpečení** — autentizace, dvoufaktorová autentizace, opětovné ověření identity, zásady příkazů a URL, auditní zrcadlo, kontrolní seznam pro vystavení internetu
- **Klientské nástroje** — `mcprack-client`, `mcprack-sync-claude`, `-cursor`, `-vscode`, `mcprack-tui`
- **Automatizace** — kolekce Ansible `vitexsoftware.mcprack`
- **Servery MCP s doprovodným balíčkem** — AbraFlexi, CNB Cache, Datovka, Facebook, filesystem, Grafana, Graylog, GroupOffice, IPEX, LibreNMS, Mastodon, Ollama, Pohoda, Relate, Semaphore, Snipe-IT, Subreg, Twitter/X, Wazuh, WebDriver a další
- **Reference** — konfigurace, CLI, REST API, formáty klientů, řešení potíží
- **Vývoj** — balení serveru MCP s doprovodným balíčkem, přispívání

## Místní sestavení

### Předpoklady

```bash
sudo apt install python3-sphinx python3-shibuya-sphinx-theme
```

Nebo pomocí pip:

```bash
pip install -r requirements.txt
```

### Sestavení HTML

```bash
make html
# Výstup: build/html/index.html
```

Další formáty: `make epub`, `make latex`, `make text`.

## Balíček Debian

Dokumentace je také distribuována jako balíček Debian (`mcprack-doc-cs`), který nainstaluje sestavené HTML do `/usr/share/doc/mcprack-doc-cs/html/`.

```bash
dpkg-buildpackage -b --no-sign
sudo apt install ./mcprack-doc-cs_*.deb
# Otevřít na http://localhost/mcprack-doc-cs/  (vyžaduje Apache nebo Nginx)
```

Konfigurace Apache se při instalaci aktivuje automaticky; ukázka pro Nginx se nainstaluje do `/usr/share/doc/mcprack-doc-cs/mcprack-doc-cs.nginx`.

## Standardy dokumentace

Viz [AGENTS.md](AGENTS.md). Základní pravidla: čeština; činný rod; oslovení na tykání; reStructuredText; vždy uveďte jazyk bloku kódu; dokumentujte jen vydané a implementované chování.

## Související projekty

| Projekt | Popis |
|---|---|
| [mcprack](https://github.com/VitexSoftware/mcprack) | Webová aplikace, REST API a CLI |
| [mcprack-client](https://github.com/VitexSoftware/mcprack-client) | Sdílená knihovna synchronizačních nástrojů |
| [mcprack-sync-claude](https://github.com/VitexSoftware/mcprack-sync-claude) | Synchronizace Claude Desktop / Claude Code |
| [mcprack-sync-cursor](https://github.com/VitexSoftware/mcprack-sync-cursor) | Synchronizace Cursor |
| [mcprack-sync-vscode](https://github.com/VitexSoftware/mcprack-sync-vscode) | Synchronizace VS Code / Copilot |
| [mcprack-tui](https://github.com/VitexSoftware/mcprack-tui) | Terminálová aplikace |
| [mcprack-ansible-collection](https://github.com/VitexSoftware/mcprack-ansible-collection) | Kolekce Ansible |
| [mcp-server-\*](https://github.com/VitexSoftware/mcprack#mcp-server-projects) – doprovodné projekty | Servery MCP s doprovodným balíčkem `mcprack-mcp-server-*` — viz `source/servers/` |
