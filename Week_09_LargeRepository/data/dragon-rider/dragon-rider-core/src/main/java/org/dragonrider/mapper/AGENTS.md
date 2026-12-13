# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/mapper`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **mapper**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.mapper` (main): Provides interfaces and abstraction to implement mapping from beans to storage technology.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventMapper.java` | rozhranie | extends `Mapper` | Specialization of mapper for Events |
| `FeatureMapper.java` | rozhranie | extends `Mapper` | Specialization of the interface. |
| `Mapper.java` | rozhranie | — | Mapping from Store to Java. |
| `PropertyMapper.java` | rozhranie | extends `Mapper` | Specialization of `Mapper` for `Property`. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
