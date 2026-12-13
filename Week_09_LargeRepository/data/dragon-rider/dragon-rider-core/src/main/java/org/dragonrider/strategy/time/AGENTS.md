# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/strategy/time`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [strategy](../AGENTS.md) › **time**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.strategy.time` (main): Provides flipping strategies time-oriented (ReleaseDate, OfficeHours..)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `HourInterval.java` | trieda | — | Date Interval. |
| `OfficeHourStrategy.java` | trieda | extends `RevolvingDoctrine` | Implemenetation of an office hour strategy. |
| `ReleaseDateFlipStrategy.java` | trieda | extends `RevolvingDoctrine` | The feature will be flipped after release date is reached. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
