# AGENTS.md — `dragon-rider-web/src/main/resources/static/js/jquery`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [resources](../../../AGENTS.md) › [static](../../AGENTS.md) › [js](../AGENTS.md) › **jquery**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Knižnica jQuery (a jQuery UI) – kód tretej strany.

## Súbory

- `jquery-1.7.2.min.js` — JavaScript.
- `jquery-1.9.1.js` — JavaScript.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
