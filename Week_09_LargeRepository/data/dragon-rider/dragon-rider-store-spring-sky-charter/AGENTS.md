# AGENTS.md — `dragon-rider-store-spring-sky-charter`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-spring-sky-charter**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Integrácia so Spring Cloud Config: `DragonRiderEnvironmentRepository` (DragonRider ako backend config servera) a `DragonRiderPropertySourceLocator` (properties ako Spring PropertySource).

## Závislosti (z `pom.xml`)

- `dragon-rider-spring-boot-starter`, `dragon-rider-utils-json`, `spring-cloud-config-server`, `commons-logging`
- test: `junit`, `dragon-rider-test`, `jcl-over-slf4j`, `logback-classic`, `spring-test`

Modul obsahuje 5 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-spring-sky-charter` (štandardný Maven layout).

## Súbory

- `.springBeans` — Konfigurácia Spring Tools (IDE), pre build nepodstatná.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-spring-sky-charter -am test`.
