# AGENTS.md — `dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-webapi](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [main](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [web](../../AGENTS.md) › [api](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api.resources` (main): REST Resources of the API

## Podpriečinky

- [`domain/`](domain/AGENTS.md) — Balíček `org.dragonrider.web.api.resources.domain` (main): POJO used in REST interfaces (ApiBeans)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractResource.java` | abstraktná trieda | — | SuperClass for common injections. |
| `DragonRiderResource.java` | trieda | extends `AbstractResource` | This is the parent class for DRAGONRIDER the REST API. |
| `FeatureResource.java` | trieda | extends `AbstractResource` | Represent a feature as WebResource. |
| `GroupResource.java` | trieda | extends `AbstractResource` | WebResource representing a group of features. |
| `MonitoringResource.java` | trieda | extends `AbstractResource` | Monitoring Resource. |
| `PropertyResource.java` | trieda | extends `AbstractResource` | WebResource representing the store. |
| `PropertyStoreResource.java` | trieda | extends `AbstractResource` | — |
| `RelicVaultResource.java` | trieda | extends `AbstractResource` | WebResource representing the store. |
| `RuntimeExceptionMapper.java` | trieda | implements `ExceptionMapper` | Encapsulation of exception during `FeatureWebService` accesses. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
