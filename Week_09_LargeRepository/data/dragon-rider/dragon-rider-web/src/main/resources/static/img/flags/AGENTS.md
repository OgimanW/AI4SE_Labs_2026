# AGENTS.md — `dragon-rider-web/src/main/resources/static/img/flags`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [resources](../../../AGENTS.md) › [static](../../AGENTS.md) › [img](../AGENTS.md) › **flags**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Vlajky jazykov pre prepínač lokalizácie konzoly.

## Binárne zdroje

5 súborov (obrázky/fonty): `flagEnglish.png`, `flagFrance.png`, `flagGermany.png`, `flagJapanese.png`, `flagMexico.png`

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
