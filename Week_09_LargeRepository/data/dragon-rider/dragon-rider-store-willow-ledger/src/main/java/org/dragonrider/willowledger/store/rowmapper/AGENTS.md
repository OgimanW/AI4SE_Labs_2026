# AGENTS.md — `dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store/rowmapper`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-store-willow-ledger](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [main](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [willowledger](../../AGENTS.md) › [store](../AGENTS.md) › **rowmapper**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.willowledger.store.rowmapper` (main): Spring rowmappers which marshall ResultSet into POJO

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `CustomPropertyRowMapper.java` | trieda | extends `JdbcPropertyMapper`; implements `RowMapper` | Convert resultset into `EstateScroll`. |
| `EventRowMapper.java` | trieda | extends `JdbcEventMapper`; implements `RowMapper` | Mapper to unmarshell an `Event` from result. |
| `FeatureRowMapper.java` | trieda | implements `RowMapper` | Mapper to convert result into |
| `HitCountRowMapper.java` | trieda | implements `RowMapper` | Technical Row Mapper. |
| `RoleRowMapper.java` | trieda | implements `RowMapper` | Implementation of JDBC store using Spring JDBC. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
