# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/placeholder`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [spring](../AGENTS.md) › **placeholder**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.spring.placeholder` (main): Substitutions in Spring XML Definition files with @dragonriderProperty

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderPropertiesPlaceHolderConfigurer.java` | trieda | implements `BeanFactoryPostProcessor`, `BeanFactoryAware`, `Ordered`, `BeanNameAware` | PostProcessorFactory used to perform replacement of @dragonriderProperty{""} in XML files by property value. |
| `PropertiesPlaceHolderBeanDefinitionVisitor.java` | trieda | extends `BeanDefinitionVisitor` | Pattern Bean Visitor. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
