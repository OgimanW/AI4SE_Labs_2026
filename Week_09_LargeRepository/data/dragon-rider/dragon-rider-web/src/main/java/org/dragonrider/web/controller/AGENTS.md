# AGENTS.md — `dragon-rider-web/src/main/java/org/dragonrider/web/controller`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **controller**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.controller` (main) – webové kontroléry.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractController.java` | abstraktná trieda | — | Display view. |
| `AdminConsoleController.java` | rozhranie | — | Display view. |
| `AuditController.java` | trieda | extends `AbstractController` | Audit Controller to display audit information |
| `FeatureUsageController.java` | trieda | extends `AbstractController` | Controller for main class |
| `FeaturesController.java` | trieda | extends `AbstractController` | Controller for main class |
| `HomeController.java` | trieda | extends `AbstractController` | Controller for main class |
| `InfosController.java` | trieda | extends `AbstractController` | Controller for main class |
| `NotFoundController.java` | trieda | extends `AbstractController` | Redirecto to 404 page |
| `OperationsController.java` | trieda | extends `AbstractController` | Mini API to get informations through AJAX in JSON. |
| `PropertiesController.java` | trieda | extends `AbstractController` | Controller for main class |
| `SettingsController.java` | trieda | extends `AbstractController` | Controller for main class |
| `StaticResourceController.java` | trieda | extends `AbstractController` | Load static resource and create response, overriding content type. |
| `TimeSeriesController.java` | trieda | extends `AbstractController` | Display features metaData. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
