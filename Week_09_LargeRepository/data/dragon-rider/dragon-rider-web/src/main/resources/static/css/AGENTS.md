# AGENTS.md — `dragon-rider-web/src/main/resources/static/css`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [resources](../../AGENTS.md) › [static](../AGENTS.md) › **css**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Štýly konzoly (Bootstrap + vlastné úpravy).

## Súbory

- `bootstrap-datetimepicker.min.css` — Štýly.
- `bootstrap-responsive.min.css` — Štýly.
- `bootstrap.min.css` — Štýly.
- `dashboard.css` — Štýly.
- `font-awesome-3.2.1.css` — Štýly.
- `jquery.dataTables.min.css` — Štýly.
- `style.css` — Štýly.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
