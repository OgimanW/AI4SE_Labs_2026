# AGENTS.md — `dragon-rider-web/src/main/resources/static/js/jqplot`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [resources](../../../AGENTS.md) › [static](../../AGENTS.md) › [js](../AGENTS.md) › **jqplot**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Knižnica jqPlot (grafy pre audit/monitoring) – kód tretej strany.

## Podpriečinky

- [`plugins/`](plugins/AGENTS.md) — Pluginy jqPlot (renderery osí, koláčov, legend...) – kód tretej strany.

## Súbory

- `jquery.jqplot.min.css` — Štýly.
- `jquery.jqplot.min.js` — JavaScript.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
