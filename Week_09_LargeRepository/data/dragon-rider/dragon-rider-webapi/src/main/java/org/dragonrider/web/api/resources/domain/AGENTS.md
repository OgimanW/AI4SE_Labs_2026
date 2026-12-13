# AGENTS.md — `dragon-rider-webapi/src/main/java/org/dragonrider/web/api/resources/domain`

Cesta: [dragon-rider](../../../../../../../../../../AGENTS.md) › [dragon-rider-webapi](../../../../../../../../../AGENTS.md) › [src](../../../../../../../../AGENTS.md) › [main](../../../../../../../AGENTS.md) › [java](../../../../../../AGENTS.md) › [org](../../../../../AGENTS.md) › [dragonrider](../../../../AGENTS.md) › [web](../../../AGENTS.md) › [api](../../AGENTS.md) › [resources](../AGENTS.md) › **domain**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api.resources.domain` (main): POJO used in REST interfaces (ApiBeans)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AuthorizationsManagerApiBean.java` | trieda | — | — |
| `BarChartApiBean.java` | trieda | — | Representation of a barchart for the API. |
| `BarSeriesApiBean.java` | trieda | — | Target bean to display a bar series. |
| `CacheApiBean.java` | trieda | — | Information of Cache. |
| `DragonRiderStatusApiBean.java` | trieda | — | API Bean to represent dragonrider. |
| `EventRepositoryApiBean.java` | trieda | — | Bean to represent the event repository. |
| `FeatureApiBean.java` | trieda | — | Representation of a feature within Web API. |
| `FeatureMonitoringApiBean.java` | trieda | — | Bean of target monitoring. |
| `GroupApiBean.java` | trieda | — | Class representing a group. |
| `GroupDescApiBean.java` | trieda | — | Class representing a group. |
| `PieChartApiBean.java` | trieda | — | Representation of a pieChart. |
| `PieSectorApiBean.java` | trieda | — | Target bean to display a pie sector. |
| `PropertyApiBean.java` | trieda | — | Abstract representation of `Property` as webbean. |
| `PropertyStoreApiBean.java` | trieda | — | List available Properties |
| `RelicVaultApiBean.java` | trieda | — | Representation of the store. |
| `ToggleDoctrineApiBean.java` | trieda | — | Bean for flipping strategy |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
