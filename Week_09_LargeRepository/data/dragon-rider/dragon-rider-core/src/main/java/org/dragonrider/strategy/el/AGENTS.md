# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/strategy/el`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [strategy](../AGENTS.md) › **el**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.strategy.el` (main): Provides a flipping strategy with a expression language analyzer (Boole Algebra).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ExpressionFlipStrategy.java` | trieda | extends `RevolvingDoctrine`; implements `Serializable` | Allow to parse target expression. |
| `ExpressionNode.java` | trieda | — | Storage of an node in expression tree. |
| `ExpressionOperator.java` | enum | — | Enumeration to list operator handles by engine `ExpressionParser`. |
| `ExpressionParser.java` | trieda | — | Syntax Parser for expression as ( (sampleA\|sampleB) & (C\|D\|!B) & !(A\|D) ) \| ( (A&B&C)\|(C&D)\|(A\|B&D) ) to be converted as : +------------ OR ---------------+ / \ +--------- AND -… |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
