# AGENTS.md — `dragon-rider-web/src/main/resources/static`

Cesta: [dragon-rider](../../../../../AGENTS.md) › [dragon-rider-web](../../../../AGENTS.md) › [src](../../../AGENTS.md) › [main](../../AGENTS.md) › [resources](../AGENTS.md) › **static**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Statické zdroje konzoly servírované cez `StaticResourceController`: CSS, fonty, obrázky, JavaScript.

## Podpriečinky

- [`css/`](css/AGENTS.md) — Štýly konzoly (Bootstrap + vlastné úpravy).
- [`font/`](font/AGENTS.md) — Ikonové fonty (glyphicons) pre Bootstrap.
- [`img/`](img/AGENTS.md) — Obrázky konzoly (logo, pozadia); podpriečinky podľa kategórie.
- [`js/`](js/AGENTS.md) — JavaScript konzoly: vlastné `dragon-rider.js`, `dragon-rider-client.js`, `base.js` + knižnice tretích strán (Bootstrap, DataTables, datetimepicker).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
