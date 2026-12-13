# AGENTS.md — `dragon-rider-herald-hall/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-herald-hall](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-herald-hall` (konfigurácie, testovacie dáta).

## Súbory

- `dragon-rider-herald-hall-config.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-rider-herald-hall-features.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `main.cmd` — Windows skript pre spustenie (testy CLI).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-herald-hall -am test`.
