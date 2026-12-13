# AGENTS.md — `dragon-rider-store-ember-ledger`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-ember-ledger**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Read-only property store nad Netflix Archaius (`PropertyStoreEmberLedger`, `DragonRiderPolledConfigurationSource`).

## Závislosti (z `pom.xml`)

- `dragon-rider-store-guild-charter`, `archaius-core`, `spring-core`, `spring-context`
- test: `junit`, `dragon-rider-test`, `jcl-over-slf4j`, `logback-classic`, `spring-test`

Modul obsahuje 5 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-ember-ledger` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-ember-ledger -am test`.
