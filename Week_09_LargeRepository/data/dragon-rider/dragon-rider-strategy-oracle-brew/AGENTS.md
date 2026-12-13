# AGENTS.md — `dragon-rider-strategy-oracle-brew`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-strategy-oracle-brew**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Flipping stratégia založená na pravidlách Drools (`DragonRiderOracleBrewToggleDoctrine`, `DragonRiderOracleBrewService`).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `drools-core`, `drools-compiler`
- test: `junit`

Modul obsahuje 7 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-strategy-oracle-brew` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Testovacie pravidlá: `src/test/resources/*.drl`, `META-INF/kmodule.xml`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-strategy-oracle-brew -am test`.
