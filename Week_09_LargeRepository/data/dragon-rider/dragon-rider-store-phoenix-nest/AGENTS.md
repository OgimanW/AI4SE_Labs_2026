# AGENTS.md — `dragon-rider-store-phoenix-nest`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-phoenix-nest**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko a cache v Redis cez Jedis (`RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `jedis`, `jansi`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-phoenix-nest` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-phoenix-nest -am test`.
