# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/store/kv`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [store](../AGENTS.md) › **kv**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.store.kv` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `KeyValueDriver.java` | rozhranie | — | Minimal implementation of key/Store. |
| `KeyValueEventRepository.java` | trieda | extends `AbstractEventRepository` | Common implementation of time-series and audit using J/V stores. |
| `KeyValuePropertyStore.java` | trieda | extends `AbstractPropertyStore` | Property store to work with key/value. |
| `KeyValueRelicVault.java` | abstraktná trieda | extends `AbstractRelicVault` | Superclass to work with Key/Value Stores. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
