# AGENTS.md — `dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter/source`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-store-spring-sky-charter](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [main](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [spring](../../AGENTS.md) › [skycharter](../AGENTS.md) › **source**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.spring.skycharter.source` (main): Use DragonRider as data source for Spring Cloud Config

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderBootstrapConfiguration.java` | trieda | — | Custom bootstrap configuration to fetch properties from DRAGONRIDER as Well. |
| `DragonRiderPropertySource.java` | trieda | extends `EnumerablePropertySource` | Implementation of spring config `PropertySource` to inject properties from DragonRider (property Store). |
| `DragonRiderPropertySourceLocator.java` | trieda | implements `PropertySourceLocator` | Provide a bridge to load DRAGONRIDER properties as source for Spring Cloud Config. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-spring-sky-charter -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
