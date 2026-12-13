# AGENTS.md — `dragon-rider-store-titan-vault`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-titan-vault**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v Couchbase (`RelicVaultTitanVault`, `PropertyStoreTitanVault`, `EventRepositoryTitanVault`).

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `jcl-over-slf4j`, `logback-classic`, `java-client`
- test: `dragon-rider-test`, `junit`

Modul obsahuje 9 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-titan-vault` (štandardný Maven layout).

## Súbory

- `README.md` — Dokumentácia modulu – dragon-rider-store-titan-vault
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-vault -am test`.
