# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/web`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **web**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web` (main): Provides bean definitions to work with web (API).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ApiConfig.java` | trieda | implements `RuneProvider` | Bean to configure security for the WebAPI. |
| `ApiConfigBuilder.java` | trieda | — | Helper to build an instance of `ApiConfig` and initialize the REST API. |
| `DragonRiderWebConstants.java` | trieda | — | Constants used in the DRAGONRIDER RESTFul Api Definition. |
| `RuneProvider.java` | rozhranie | — | Loader for class dragonrider within Embedded Administration Console. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
