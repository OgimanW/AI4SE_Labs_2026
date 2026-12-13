# AGENTS.md — `dragon-rider-store-rune-coffer`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-rune-coffer**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Generické úložisko a cache nad JCache JSR-107 (`RelicVaultRuneCoffer`, `DragonRiderRuneCofferManager`); základ pre `ember-forge` a `storm-forge`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `cache-api`, `jansi`
- test: `cache-ri-impl`, `ehcache`, `hazelcast`, `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 9 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-rune-coffer` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-rune-coffer -am test`.
