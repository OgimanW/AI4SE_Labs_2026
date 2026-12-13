# AGENTS.md — `dragon-rider-store-raven-roost/src/main/java/org/dragonrider/store`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-raven-roost](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.store` (main): RelicVault for RAVENROOST.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositoryRavenRoost.java` | trieda | extends `AbstractEventRepository` | Provides implementation of `EventRepository` working with RAVENROOST storage. |
| `PropertyStoreRavenRoost.java` | trieda | extends `AbstractPropertyStore` | Store `Property` into RavenRoost. |
| `RelicVaultRavenRoost.java` | trieda | extends `AbstractRelicVault` | `RelicVault` to persist data into |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-raven-roost -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
