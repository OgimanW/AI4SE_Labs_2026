# AGENTS.md — `dragon-rider-strategy-oracle-brew/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-strategy-oracle-brew](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-strategy-oracle-brew` (konfigurácie, testovacie dáta).

## Podpriečinky

- [`META-INF/`](META-INF/AGENTS.md) — Metadáta (`META-INF`) na classpath.

## Súbory

- `dragon-rider-drl.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-rider-kbase.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-riderOracleBrewSample.drl` — Drools pravidlá (testovacie).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-strategy-oracle-brew -am test`.
