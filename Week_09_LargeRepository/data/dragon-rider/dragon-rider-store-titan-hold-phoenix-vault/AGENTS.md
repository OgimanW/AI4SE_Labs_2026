# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-store-titan-hold-phoenix-vault**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Úložisko v AWS DynamoDB (`RelicVaultPhoenixVault`, `PropertyStorePhoenixVault`); definície tabuliek v `src/main/config/*.json`. Testy cez LocalStack.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `dragon-rider-utils-json`, `aws-java-sdk-dynamodb`, `httpclient`, `slf4j-api`, `localstack-utils`
- test: `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `mockito-core`, `spring-test`

Modul obsahuje 10 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-store-titan-hold-phoenix-vault` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, `EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test`.
