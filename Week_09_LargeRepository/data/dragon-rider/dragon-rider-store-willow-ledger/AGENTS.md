# AGENTS.md — `dragon-rider-store-willow-ledger`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-willow-ledger**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko cez Spring `JdbcTemplate`: `TreasuryLedger` (features), `CustodyLedger` (properties), `AuditLedger` (udalosti); row mapery v `store/rowmapper`. Testy na HSQLDB.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `spring-jdbc`, `spring-context`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `hsqldb`, `spring-test`

Modul obsahuje 19 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-willow-ledger` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test`.
