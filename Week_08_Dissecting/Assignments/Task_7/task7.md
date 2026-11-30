# Task 7: Lokálny MCP server

**Coding assistant:** Claude Code (desktop app, Code tab)

Vytvoril som jednoduchý lokálny MCP server `caveman` v Pythone (knižnica FastMCP) s jedným nástrojom:

- **`to_caveman(text, max_slov=5, unga_bunga=True)`** prekladá slovenský text do pravekej „caveman“ reči: vyhodí zdvorilosti a výplňové slová, rozseká text na krátke vety a slovesá dá do rozkazovacieho spôsobu.

## Súbory

| Súbor | Účel |
|---|---|
| `caveman_mcp.py` | MCP server s nástrojom `to_caveman` (komunikuje cez stdio) |
| `.mcp.json` | konfigurácia, podľa ktorej Claude Code server spustí, keď je tento priečinok otvorený ako projekt |
| `requirements.txt` | závislosť (`mcp`) |

## Spustenie

```powershell
pip install -r requirements.txt
```

Claude Code server načíta z `.mcp.json` sám. Druhá možnosť je registrácia pre všetky projekty:

```powershell
claude mcp add caveman -s user -- python "C:\cesta\k\task 7\caveman_mcp.py"
```

## Dôkaz použitia

Na prompt „použi nástroj to_caveman na vetu: Mohol by si mi prosím vysvetliť, čo je API?“
Claude Code zavolal nástroj `mcp__caveman__to_caveman` s textom:

> „Mohol by si mi prosím vysvetliť, čo je API?“

Výsledok (s predvolenými parametrami):

> **Vysvetli čo je api. Hmpf!**

(Screenshot volania: `unga bunga mcp.png`)
