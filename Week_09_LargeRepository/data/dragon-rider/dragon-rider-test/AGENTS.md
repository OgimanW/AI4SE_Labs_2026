# AGENTS.md — `dragon-rider-test`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Zdieľaná testovacia podpora: abstraktné kontraktové testy `RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`, asserty `AssertDragonRider` a testovacie dáta `test-dragon-rider-features.xml`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `jcl-over-slf4j`, `logback-classic`, `junit`
- test: `hsqldb`, `mockito-all`, `spring-jdbc`

Modul obsahuje 16 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-test` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Kód je v `src/main` (nie `src/test`), lebo ho ako závislosť so scope `test` používajú ostatné moduly. Zmena `test-dragon-rider-features.xml` alebo `TestsDragonRiderConstants` ovplyvní testy všetkých store modulov – pred zmenou pozri, kto ich dedí.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-test -am test`.
