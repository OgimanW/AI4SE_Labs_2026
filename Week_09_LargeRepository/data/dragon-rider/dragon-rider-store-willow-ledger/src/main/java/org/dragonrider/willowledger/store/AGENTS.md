# AGENTS.md — `dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-willow-ledger](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [willowledger](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.willowledger.store` (main): Implementation of RelicVault to persist data into RDBMS through JDBC

## Podpriečinky

- [`dto/`](dto/AGENTS.md) — Balíček `org.dragonrider.willowledger.store.dto` (main) – dátové prenosové objekty.
- [`rowmapper/`](rowmapper/AGENTS.md) — Balíček `org.dragonrider.willowledger.store.rowmapper` (main): Spring rowmappers which marshall ResultSet into POJO

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AuditLedger.java` | trieda | extends `AbstractEventRepository` | Implementation of `EventRepository` to leverage on Spring Security. |
| `CustodyLedger.java` | trieda | extends `AbstractPropertyStore` | Implementation of `PropertyStore` with WillowLedger. |
| `TreasuryLedger.java` | trieda | extends `AbstractRelicVault` | Implementation of `RelicVault` to work with RDBMS through JDBC. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
