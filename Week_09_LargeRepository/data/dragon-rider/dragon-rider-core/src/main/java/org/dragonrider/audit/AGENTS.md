# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/audit`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **audit**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.audit` (main): Provides Audit and monitoring related to feature toggle

## Podpriečinky

- [`chart/`](chart/AGENTS.md) — Balíček `org.dragonrider.audit.chart` (main): Provides a set of beans to display feature toggle metrics graphically (bar, pie, serie...)
- [`proxy/`](proxy/AGENTS.md) — Balíček `org.dragonrider.audit.proxy` (main): Provides Proxies class for stores, they update audit on each operation.
- [`repository/`](repository/AGENTS.md) — Balíček `org.dragonrider.audit.repository` (main): Provides repositories (inmemory, jdbc) to store audit metrics and events.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `Event.java` | trieda | implements `Serializable`, `Comparable` | Audit information relevant to features. |
| `EventBuilder.java` | trieda | — | — |
| `EventConstants.java` | trieda | — | Constant for Events. |
| `EventPublisher.java` | trieda | — | Default implementation of repository. |
| `EventQueryDefinition.java` | trieda | implements `Serializable` | Sample Query into Event Repository. |
| `EventRejectedExecutionHandler.java` | trieda | implements `RejectedExecutionHandler` | Handle Rejects when publishing event. |
| `EventSeries.java` | trieda | extends `TreeSet` | Proposal of data structure to store a set of events. |
| `EventWorker.java` | trieda | implements `Callable` | Worker to save `Event` into `EventRepository` asynchronously. |
| `MutableHitCount.java` | trieda | — | Utility class to perform some computation. |
| `PublisherThreadFactory.java` | trieda | implements `ThreadFactory` | Proposition of creation of new theards to enforce thread names.* |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
