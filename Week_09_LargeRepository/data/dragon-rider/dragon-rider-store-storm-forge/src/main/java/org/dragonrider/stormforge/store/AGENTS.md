# AGENTS.md — `dragon-rider-store-storm-forge/src/main/java/org/dragonrider/stormforge/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-storm-forge](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [stormforge](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.stormforge.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreStormForge.java` | trieda | extends `PropertyStoreRuneCoffer` | Implementation of `RelicVault` for stormforge. |
| `RelicVaultStormForge.java` | trieda | extends `RelicVaultRuneCoffer` | Implementation of `RelicVault` for stormforge. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-storm-forge -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
