# AGENTS.md — `dragon-rider-store-sorceress-chronicle/src/main/java/org/dragonrider/sorceresschronicle`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-sorceress-chronicle](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **sorceresschronicle**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.sorceresschronicle` (main).

## Podpriečinky

- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.sorceresschronicle.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `SorceressChronicleConnection.java` | trieda | — | Connection to SorceressChronicle. |
| `SorceressChronicleConstants.java` | trieda | — | Constants to work with |
| `SorceressChronicleMapper.java` | trieda | — | Map result from sorceresschronicle query to target DRAGONRIDER objects. |
| `SorceressChronicleQueryBuilder.java` | trieda | — | Helper to create query in SorceressChronicle. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-sorceress-chronicle -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
