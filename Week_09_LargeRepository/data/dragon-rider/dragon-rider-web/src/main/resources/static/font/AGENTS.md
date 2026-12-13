# AGENTS.md — `dragon-rider-web/src/main/resources/static/font`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [resources](../../AGENTS.md) › [static](../AGENTS.md) › **font**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Ikonové fonty (glyphicons) pre Bootstrap.

## Súbory

- `FontAwesome.otf`
- `fontawesome-webfont.svgz`

## Binárne zdroje

5 súborov (obrázky/fonty): `fontawesome-webfont.eot`, `fontawesome-webfont.svg`, `fontawesome-webfont.ttf`, `fontawesome-webfont.woff`, `fontawesome-webfontd41d.eot`

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
