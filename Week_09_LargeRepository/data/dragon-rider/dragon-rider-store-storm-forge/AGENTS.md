# AGENTS.md — `dragon-rider-store-storm-forge`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-storm-forge**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko a cache nad Hazelcast cez JCache (`RelicVaultStormForge`, `CacheManagerStormForge`).

## Závislosti (z `pom.xml`)

- `dragon-rider-store-rune-coffer`, `hazelcast`, `jansi`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 6 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-storm-forge` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-storm-forge -am test`.
