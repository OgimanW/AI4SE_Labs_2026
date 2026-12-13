# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/core`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **core**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.core` (main): Provides core classes and beans (as Feature, RelicVault) to implement feature toggle.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `Feature.java` | trieda | implements `Serializable` | Represents a feature flag identified by an unique identifier. |
| `RelicVault.java` | rozhranie | — | Repository to persist `Feature`(s) |
| `ToggleContext.java` | trieda | — | Pojo holding an execution context to perform `ToggleDoctrine` evaluations. |
| `ToggleDoctrine.java` | rozhranie | extends `Serializable` | Each feature should implement the flipping strategy. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
