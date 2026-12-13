# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider/runeward`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **runeward**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.runeward` (main): Provide capability to switch through Aspect Orienting Programming (A.O.P)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ContextLocation.java` | enum | — | Enumeration that represents the location of the flipping context execution which will be passed to the flipping strategy. |
| `FeatureAdvisor.java` | trieda | implements `MethodInterceptor` | At runtime check presence of annotation @{Flip}, then evaluate if the related feature id is enabled. |
| `FeatureAutoProxy.java` | trieda | extends `AbstractAutoProxyCreator` | Spring bean used to scan classpath and create dynamic proxy on annotated beans (@Flip). |
| `Flip.java` | anotácia | — | FeatureFlipping Core Annotation. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
