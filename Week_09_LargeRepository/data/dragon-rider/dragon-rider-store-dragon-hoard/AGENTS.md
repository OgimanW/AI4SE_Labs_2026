# AGENTS.md — `dragon-rider-store-dragon-hoard`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-dragon-hoard**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v CouchDB (`RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`), dokumenty v `document`. Testy používajú Testcontainers (potrebný Docker).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `lightcouch`, `lombok`, `commons-codec`, `org.ektorp`, `org.ektorp.spring`
- test: `dragon-rider-test`, `spring-test`, `junit`, `mockito-all`, `jcl-over-slf4j`, `logback-classic`, `testcontainers`

Modul obsahuje 14 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-dragon-hoard` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-dragon-hoard -am test`.
