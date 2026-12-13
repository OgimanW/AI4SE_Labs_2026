# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/property/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [property](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.property.store` (main): Provides default stores to persist Properties (InMemory and JDBC).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractPropertyStore.java` | abstraktná trieda | implements `PropertyStore` | Superclass for any property store. |
| `EstateLedger.java` | trieda | extends `AbstractPropertyStore` | Access information related to properties within database. |
| `InMemoryPropertyStore.java` | trieda | extends `AbstractPropertyStore` | Implementation of `PropertyStore` to keep properties in memory. |
| `JdbcPropertyMapper.java` | trieda | — | Convert resultset into `EstateScroll`. |
| `PropertyStore.java` | rozhranie | — | CRUD repository to perform operation on properties. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
