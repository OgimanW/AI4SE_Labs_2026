# Úloha 9 – Konfigurácia coding asistenta

**Coding asistent:** Claude Code (desktopová aplikácia, záložka Code).

Claude Code nemá jeden konfiguračný súbor. Nastavenia sú rozdelené do viacerých súborov
na dvoch úrovniach:

- **globálne (pre všetky projekty)** – priečinok `~\.claude\` a súbor `~\.claude.json`,
- **projektové (iba tento repozitár)** – priečinok `.claude\` v koreni repozitára a `AGENTS.md`.

Globálne súbory sú mimo repozitára, preto som ich skopíroval do `config/`. Projektové súbory
už v repozitári sú, takže uvádzam len ich cestu.

## Zmeny z Week 8 a kde sú uložené

| Úloha | Zmena | Pôvodné umiestnenie | Odovzdaný súbor |
|---|---|---|---|
| Task 1 – system prompt | odpovedať po slovensky + veta „TL;DR:“ na konci | `~\.claude\CLAUDE.md` | [`config/user-claude/CLAUDE.md`](config/user-claude/CLAUDE.md) |
| Task 2 – slash command | `/zhrnutie` – krátke zhrnutie konverzácie | `~\.claude\commands\zhrnutie.md` | [`config/user-claude/commands/zhrnutie.md`](config/user-claude/commands/zhrnutie.md) |
| Task 3 – AGENTS.md | popis repozitára pre agentov | `AGENTS.md` (koreň repozitára) | [`/AGENTS.md`](../../../AGENTS.md) |
| Task 4 – profil | subagent `caveman` (model `sonnet`, nástroje `Read, Grep, Glob`, vlastný system prompt) | `~\.claude\agents\caveman.md` | [`config/user-claude/agents/caveman.md`](config/user-claude/agents/caveman.md) |
| Task 5 – skill | `pravek-datum` (SKILL.md + Python skript) | `.claude\skills\pravek-datum\` | [`/.claude/skills/pravek-datum/`](../../../.claude/skills/pravek-datum/SKILL.md) |
| Task 6 – subagenti | žiadna nová konfigurácia; spúšťal sa subagent `caveman` z Task 4 | – | – |
| Task 7 – MCP server | server `caveman` s nástrojom `to_caveman`, registrovaný pre používateľa (user scope) | kľúč `mcpServers` v `~\.claude.json` | [`config/user-claude.json.mcpServers.json`](config/user-claude.json.mcpServers.json) |
| Task 8 – pravidlo | každý nový `.txt`/`.md` končí riadkom „Všetci sa klanajte pred Unga Bunga“ | `.claude\rules\unga-bunga.md` | [`/.claude/rules/unga-bunga.md`](../../../.claude/rules/unga-bunga.md) |
| ostatné | status line, hlasové zadávanie, kanál aktualizácií, notifikácie | `~\.claude\settings.json` | [`config/user-claude/settings.json`](config/user-claude/settings.json) |

Projektový súbor `.claude\settings.local.json` obsahuje iba povolenia na čítanie priečinka
`~\.claude` (pridané počas práce), žiadnu zmenu zo zadaní. Je to lokálny súbor, ktorý git
ignoruje, preto v repozitári nie je.

## Cenzúra citlivých údajov

- V konfiguračných súboroch nie je žiadny API kľúč (Claude Code je prihlásený cez účet, nie kľúčom).
- `~\.claude\.credentials.json` (prihlasovacie tokeny) **neodovzdávam**.
- Z `~\.claude.json` odovzdávam **iba** časť `mcpServers`. Zvyšok súboru obsahuje údaje o účte
  (`oauthAccount`, `userID`, `machineID`) a cache aplikácie.
- Meno používateľa v cestách je nahradené za `<USER>` (v `settings.json` a v MCP konfigurácii).
  Inak sú kópie zhodné s pôvodnými súbormi.

## Poznámka k MCP serveru

Server je zaregistrovaný na cestu `Desktop\task 8\task 7\caveman_mcp.py`, kde som ho pôvodne
vytvoril. Rovnaký kód je v repozitári v [`Task_7/caveman_mcp.py`](../Task_7/caveman_mcp.py),
kde ho spúšťa aj projektový [`Task_7/.mcp.json`](../Task_7/.mcp.json).

Všetci sa klanajte pred Unga Bunga
