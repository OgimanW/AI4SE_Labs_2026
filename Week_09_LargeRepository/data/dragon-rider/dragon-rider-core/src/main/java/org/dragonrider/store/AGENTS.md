# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/store`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.store` (main): Provides default stores to persist features (InMemory and JDBC).

## Podpriečinky

- [`kv/`](kv/AGENTS.md) — Balíček `org.dragonrider.store.kv` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractRelicVault.java` | abstraktná trieda | implements `RelicVault` | SuperClass for stores. |
| `InMemoryRelicVault.java` | trieda | extends `AbstractRelicVault` | Storing states of feature inmemory with initial values. |
| `JdbcEventMapper.java` | trieda | — | Map resultset into `Event` |
| `JdbcFeatureMapper.java` | trieda | — | Map resultset into `Feature` |
| `JdbcQueryBuilder.java` | trieda | — | Create JDBC queries for DRAGONRIDER with capabilities to |
| `JdbcStoreConstants.java` | trieda | — | Specialization of a Feature store to add sql query. |
| `RelicLedger.java` | trieda | extends `AbstractRelicVault` | Implementation of `RelicVault` to work with RDBMS through JDBC. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
