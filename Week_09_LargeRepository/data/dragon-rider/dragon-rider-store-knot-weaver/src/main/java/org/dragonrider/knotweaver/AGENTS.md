# AGENTS.md — `dragon-rider-store-knot-weaver/src/main/java/org/dragonrider/knotweaver`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-knot-weaver](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **knotweaver**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.knotweaver` (main): Constants and utilities relative to store implementations.

## Podpriečinky

- [`mapper/`](mapper/AGENTS.md) — Balíček `org.dragonrider.knotweaver.mapper` (main): Mapping of KnotWeaver nodes and vertices into Features.
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.knotweaver.store` (main): Implementation of RelicVault to persist data into KnotWeaver.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderKnotWeaverConstants.java` | trieda | — | Cypher requests. |
| `DragonRiderKnotWeaverLabels.java` | enum | implements `Label` | Node of the DRAGONRIDER Graph. |
| `DragonRiderKnotWeaverRelationShips.java` | enum | implements `RelationshipType` | RelationShips of the DRAGONRIDER Graph. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-knot-weaver -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
