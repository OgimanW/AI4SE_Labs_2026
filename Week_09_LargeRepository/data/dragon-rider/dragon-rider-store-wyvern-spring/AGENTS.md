# AGENTS.md — `dragon-rider-store-wyvern-spring`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-wyvern-spring**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v Elasticsearch cez Jest (`RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`), dotazy v `WyvernSpringQueryBuilder`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `elasticsearch`, `jest`, `httpclient`, `gson`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `spring-data-elasticsearch`

Modul obsahuje 14 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-wyvern-spring` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-wyvern-spring -am test`.
