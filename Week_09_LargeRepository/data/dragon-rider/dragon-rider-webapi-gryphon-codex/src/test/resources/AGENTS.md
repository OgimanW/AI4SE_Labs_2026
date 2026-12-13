# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-webapi-gryphon-codex` (konfigurácie, testovacie dáta).

## Súbory

- `dragon-rider.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `spring-context.xml` — Spring XML aplikačný kontext.
- `test-WebApi-context.xml` — Spring XML aplikačný kontext.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test`.
