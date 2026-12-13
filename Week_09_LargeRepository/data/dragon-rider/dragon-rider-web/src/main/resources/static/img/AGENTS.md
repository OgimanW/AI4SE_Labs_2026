# AGENTS.md — `dragon-rider-web/src/main/resources/static/img`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [resources](../../AGENTS.md) › [static](../AGENTS.md) › **img**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Obrázky konzoly (logo, pozadia); podpriečinky podľa kategórie.

## Podpriečinky

- [`db/`](db/AGENTS.md) — Ikony typov úložísk zobrazované na stránke s informáciami o store.
- [`flags/`](flags/AGENTS.md) — Vlajky jazykov pre prepínač lokalizácie konzoly.
- [`icons/`](icons/AGENTS.md) — Všeobecné UI ikony konzoly.
- [`secu/`](secu/AGENTS.md) — Ikony bezpečnostných providerov (AuthorizationsManager).
- [`strategy/`](strategy/AGENTS.md) — Ikony flipping stratégií.

## Binárne zdroje

8 súborov (obrázky/fonty): `bodybg.png`, `btn_donate_LG.gif`, `disabled.png`, `dragon-rider.png`, `glyphicons-halflings-white.png`, `glyphicons-halflings.png`, `pixel.gif`, `subnavbg.png`

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
