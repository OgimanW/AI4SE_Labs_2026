# AGENTS.md — `dragon-rider-core`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-core**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Jadro knižnice: fasáda `DragonRider`, model `Feature`/`Property`, rozhrania úložísk (`RelicVault`, `PropertyStore`, `EventRepository`) s in-memory a JDBC implementáciou, flipping stratégie, audit, cache, XML parser konfigurácie a XSD schémy.

## Závislosti (z `pom.xml`)

- (žiadne compile závislosti mimo parent POM)
- test: `junit`, `hsqldb`, `commons-dbcp`, `mockito-all`, `spring-jdbc`, `jackson-databind`

Modul obsahuje 180 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-core` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Všetky ostatné moduly závisia od core – zmena verejného API (najmä rozhraní v `core`, `store`, `property/store`, `audit/repository`) sa prejaví vo všetkých store moduloch. Pri zmene XML formátu uprav aj XSD v `src/main/resources` a `XmlParser`. SQL schémy (`schema-ddl*.sql`) musia sedieť s `JdbcStoreConstants` / `JdbcQueryBuilder`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test`.
