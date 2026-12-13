# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/autowire`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [spring](../AGENTS.md) › **autowire**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.spring.autowire` (main): Provide Injection of control and autowiring through dedicated annotation.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AutowiredDRAGONRIDERBeanPostProcessor.java` | trieda | implements `BeanPostProcessor` | When Proxified, analyze bean to eventually invoke ANOTHER implementation (flip up). |
| `DRAGONRIDERFeature.java` | anotácia | — | — |
| `DRAGONRIDERProperty.java` | anotácia | — | — |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
