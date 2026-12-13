# AGENTS.md — `dragon-rider-store-goblin-vault`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-goblin-vault**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v Apache HBase (`RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`). Testy potrebujú bežiace HBase (`goblin-vault-site.xml`).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `hbase-client`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-goblin-vault` (štandardný Maven layout).

## Súbory

- `README.MD` — Dokumentácia modulu – GOBLINVAULT STORE
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-goblin-vault -am test`.
