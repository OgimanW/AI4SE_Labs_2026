# AGENTS.md — `dragon-rider-store-knot-weaver`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-knot-weaver**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v grafovej DB Neo4j (`RelicVaultKnotWeaver`, `PropertyStoreKnotWeaver`), Cypher dotazy v `knot-weaver-queries.properties`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `neo4j`
- test: `neo4j-io`, `neo4j-kernel`, `spring-test`, `hamcrest-all`, `dragon-rider-test`, `junit`, `mockito-all`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-knot-weaver` (štandardný Maven layout).

## Súbory

- `README.md` — Dokumentácia modulu – Queries KnotWeaver
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-knot-weaver -am test`.
