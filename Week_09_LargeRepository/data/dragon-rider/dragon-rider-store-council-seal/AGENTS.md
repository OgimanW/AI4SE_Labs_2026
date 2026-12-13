# AGENTS.md — `dragon-rider-store-council-seal`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-council-seal**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko features a properties v Consul key-value store (`RelicVaultCouncilSeal`, `PropertyStoreCouncilSeal`). Testy používajú `embedded-consul`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `consul-client`, `jackson-annotations`, `jackson-core`, `jackson-databind`, `jackson-datatype-guava`, `jansi`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `embedded-consul`

Modul obsahuje 8 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-council-seal` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-council-seal -am test`.
