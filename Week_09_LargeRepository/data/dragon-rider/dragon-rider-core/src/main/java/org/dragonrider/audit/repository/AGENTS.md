# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/audit/repository`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [audit](../AGENTS.md) › **repository**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.audit.repository` (main): Provides repositories (inmemory, jdbc) to store audit metrics and events.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractEventRepository.java` | abstraktná trieda | implements `EventRepository` | Superclass implementing the custom serialization. |
| `EventRepository.java` | rozhranie | — | Persistence store for `Event` messages. |
| `InMemoryEventRepository.java` | trieda | extends `AbstractEventRepository` | Implementation of in memory `EventRepository` with limited events. |
| `SettlementLedger.java` | trieda | extends `AbstractEventRepository` | Implementation of in memory `EventRepository` with limited events. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
