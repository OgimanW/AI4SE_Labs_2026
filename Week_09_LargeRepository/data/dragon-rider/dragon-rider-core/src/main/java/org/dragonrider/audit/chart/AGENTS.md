# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/audit/chart`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [audit](../AGENTS.md) › **chart**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.audit.chart` (main): Provides a set of beans to display feature toggle metrics graphically (bar, pie, serie...)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractChart.java` | abstraktná trieda | implements `Serializable` | SuperClass to produce some graphics. |
| `BarChart.java` | trieda | extends `AbstractChart` | Bean representing a histogram graph. |
| `PieChart.java` | trieda | extends `AbstractChart`; implements `Serializable` | Bean representing a pie chart. |
| `Serie.java` | trieda | implements `Serializable` | Chart item. |
| `TimeSeriesChart.java` | trieda | extends `AbstractChart` | Information for timeSerie. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
