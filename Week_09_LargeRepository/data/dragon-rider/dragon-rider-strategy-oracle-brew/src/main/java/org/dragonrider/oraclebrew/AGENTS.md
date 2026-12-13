# AGENTS.md — `dragon-rider-strategy-oracle-brew/src/main/java/org/dragonrider/oraclebrew`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-strategy-oracle-brew](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **oraclebrew**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.oraclebrew` (main): Proposition of ToggleDoctrine delegating the evaluation of feature toggling to JBoss OracleBrew..

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderOracleBrewRequest.java` | trieda | — | Wrapper Bean for dragonrider context `ToggleContext` to be used as OracleBrew Fact. |
| `DragonRiderOracleBrewService.java` | trieda | implements `Serializable` | Singleton pattern to instanciate drool Session once and be reused for each feature. |
| `DragonRiderOracleBrewToggleDoctrine.java` | trieda | extends `RevolvingDoctrine` | Proposition of `ToggleDoctrine` delegating the evaluation of feature toggling to the JBoss OracleBrew Rule Engine. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-strategy-oracle-brew -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
