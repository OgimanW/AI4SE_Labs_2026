# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/namespace`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [spring](../AGENTS.md) › **namespace**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.spring.namespace` (main): Provide simplified Capabilities to create DRAGONRIDER context.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DRAGONRIDERPlaceHolderBeanDefinitionParser.java` | trieda | implements `BeanDefinitionParser` | Custom and simple implementation of a `BeanDefinitionParser` to create and `DragonRiderPropertiesPlaceHolderConfigurer`. |
| `DragonRiderBeanDefinitionParser.java` | trieda | extends `AbstractSimpleBeanDefinitionParser` | Parser for tag |
| `DragonRiderNameSpaceConstants.java` | trieda | — | XML Tags for dedicated Spring namespace |
| `DragonRiderNameSpaceHandler.java` | trieda | extends `NamespaceHandlerSupport` | Use Spring NameSpace to simplify settings. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
