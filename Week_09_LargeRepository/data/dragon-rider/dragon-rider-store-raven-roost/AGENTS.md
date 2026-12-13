# AGENTS.md — `dragon-rider-store-raven-roost`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-raven-roost**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko/cache nad Ehcache 2 s Terracotta clusteringom (`RelicVaultRavenRoost`, `FeatureCacheProviderRavenRoost`).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `ehcache`
- test: `terracotta-toolkit-runtime`, `terracotta-toolkit-api`, `terracotta-toolkit-api-internal`, `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 13 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-raven-roost` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-raven-roost -am test`.
