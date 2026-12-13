# AGENTS.md — `dragon-rider-web/src/main/resources/static/js`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [resources](../../AGENTS.md) › [static](../AGENTS.md) › **js**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

JavaScript konzoly: vlastné `dragon-rider.js`, `dragon-rider-client.js`, `base.js` + knižnice tretích strán (Bootstrap, DataTables, datetimepicker).

## Podpriečinky

- [`jqplot/`](jqplot/AGENTS.md) — Knižnica jqPlot (grafy pre audit/monitoring) – kód tretej strany.
- [`jquery/`](jquery/AGENTS.md) — Knižnica jQuery (a jQuery UI) – kód tretej strany.

## Súbory

- `base.js` — JavaScript.
- `bootstrap-datetimepicker.min.js` — JavaScript.
- `bootstrap.js` — JavaScript.
- `dragon-rider-client.js` — JavaScript.
- `dragon-rider.js` — JavaScript.
- `jquery.dataTables.min.js` — JavaScript.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
