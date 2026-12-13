# AGENTS.md — `dragon-rider-store-sorceress-chronicle`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-sorceress-chronicle**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v Apache Cassandra (`RelicVaultSorceressChronicle`, ...), CQL v `src/main/resources/ddl-create.-cql.sql`. Testy cez `cassandra-unit`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `cassandra-driver-core`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `cassandra-unit`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-sorceress-chronicle` (štandardný Maven layout).

## Súbory

- `.toDelete` — Označovací súbor bez funkcie v builde (pravdepodobne pozostatok na zmazanie).
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-sorceress-chronicle -am test`.
