# AGENTS.md — `dragon-rider-utils-json`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-utils-json**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

JSON serializácia/deserializácia Feature, Property a Event (Jackson): `FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser`, mapery `JsonString*Mapper`.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `jackson-databind`
- test: `dragon-rider-test`, `junit`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-utils-json` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Používajú ho NoSQL store moduly na ukladanie ako JSON – zmena formátu rozbije už uložené dáta.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-utils-json -am test`.
