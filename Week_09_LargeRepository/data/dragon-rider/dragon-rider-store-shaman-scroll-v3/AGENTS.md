# AGENTS.md — `dragon-rider-store-shaman-scroll-v3`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-shaman-scroll-v3**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v MongoDB (driver 3.x): `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`, mapery v `mongo/mapper`. Testy cez in-memory `fongo`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `mongo-java-driver`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `fongo`, `spring-test`

Modul obsahuje 12 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-shaman-scroll-v3` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test`.
