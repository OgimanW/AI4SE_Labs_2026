# AGENTS.md — `dragon-rider-web/src/main/resources/static/js/jqplot/plugins`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [resources](../../../../AGENTS.md) › [static](../../../AGENTS.md) › [js](../../AGENTS.md) › [jqplot](../AGENTS.md) › **plugins**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Pluginy jqPlot (renderery osí, koláčov, legend...) – kód tretej strany.

## Súbory

- `jqplot.BezierCurveRenderer.min.js` — JavaScript.
- `jqplot.barRenderer.min.js` — JavaScript.
- `jqplot.blockRenderer.min.js` — JavaScript.
- `jqplot.bubbleRenderer.min.js` — JavaScript.
- `jqplot.canvasAxisLabelRenderer.min.js` — JavaScript.
- `jqplot.canvasAxisTickRenderer.min.js` — JavaScript.
- `jqplot.canvasOverlay.min.js` — JavaScript.
- `jqplot.canvasTextRenderer.min.js` — JavaScript.
- `jqplot.categoryAxisRenderer.min.js` — JavaScript.
- `jqplot.ciParser.min.js` — JavaScript.
- `jqplot.cursor.min.js` — JavaScript.
- `jqplot.dateAxisRenderer.min.js` — JavaScript.
- `jqplot.donutRenderer.min.js` — JavaScript.
- `jqplot.dragable.min.js` — JavaScript.
- `jqplot.enhancedLegendRenderer.min.js` — JavaScript.
- `jqplot.funnelRenderer.min.js` — JavaScript.
- `jqplot.highlighter.min.js` — JavaScript.
- `jqplot.json2.min.js` — JavaScript.
- `jqplot.logAxisRenderer.min.js` — JavaScript.
- `jqplot.mekkoAxisRenderer.min.js` — JavaScript.
- `jqplot.mekkoRenderer.min.js` — JavaScript.
- `jqplot.meterGaugeRenderer.min.js` — JavaScript.
- `jqplot.mobile.min.js` — JavaScript.
- `jqplot.ohlcRenderer.min.js` — JavaScript.
- `jqplot.pieRenderer.min.js` — JavaScript.
- `jqplot.pointLabels.min.js` — JavaScript.
- `jqplot.pyramidAxisRenderer.min.js` — JavaScript.
- `jqplot.pyramidGridRenderer.min.js` — JavaScript.
- `jqplot.pyramidRenderer.min.js` — JavaScript.
- `jqplot.trendline.min.js` — JavaScript.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
