# Úloha 3 – Ako vznikol AGENTS.md

**Coding asistent:** Claude Code (desktopová aplikácia, záložka Code), model Claude Opus.
**Výsledok:** `AGENTS.md` v koreni repozitára (tam ho Claude Code a ďalší agenti hľadajú).
Do tohto priečinka som pre odovzdanie priložil jeho kópiu [`AGENTS.md`](AGENTS.md).

## Ako to Claude Code podporuje

Vlastný súbor s inštrukciami pre Claude Code je `CLAUDE.md`. Jeho vstavaný slash príkaz `/init`
prejde repozitár a napíše `CLAUDE.md`. Samostatný príkaz na `AGENTS.md` nemá, ale stačí oň
jednoducho požiadať v prompte. Ak chceme, aby Claude Code automaticky načítal aj `AGENTS.md`,
môže ho `CLAUDE.md` importovať riadkom `@AGENTS.md`.

## Ako som to spustil

Nepoužil som `/init`. V koreni repozitára som napísal jeden obyčajný prompt:

> vytvor mi subor AGENTS.md pre tento priecinok

Agent potom pracoval sám:

1. Vypísal všetky sledované súbory (`git ls-files`), git remotes a históriu commitov. Z nich videl
   nastavenie fork/upstream a štruktúru priečinkov podľa týždňov.
2. Prečítal README súbory, `.gitignore`, niekoľko zadaní `Task_N.md`, reporty a `requirements.txt`
   a overil, ako sa spúšťajú testy a solver z Week 06.
3. Napísal `AGENTS.md`, v ktorom je: účel repozitára, štruktúra, poznámky ku každému týždňu
   (ako spustiť jednotlivé projekty), prostredie a pravidlá (neupravovať súbory lektora, nikdy
   necommitovať `.env`, bez opýtania nespúšťať skripty s platenými LLM volaniami, necommitovať
   bez požiadania).

Opakovanie nebolo potrebné. Agent ako možný ďalší krok navrhol doplniť menšie súbory `AGENTS.md`
do podpriečinkov (napr. Week 04 a Week 06).
