# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/cache`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **cache**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.cache` (main): Provides a cache proxy in ordre to limit overhead when reading Feature or Pro^perties in external storages.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DRAGONRIDERCacheManager.java` | rozhranie | — | Cache Layer on top of `RelicVault` to enhance performances. |
| `DragonRiderCacheProxy.java` | trieda | implements `RelicVault`, `PropertyStore` | Access to `RelicVault` could generate some overhead and decrease performances. |
| `InMemoryCacheEntry.java` | trieda | implements `Serializable` | Cache entry with object and inserted Date. |
| `InMemoryCacheManager.java` | trieda | implements `DRAGONRIDERCacheManager` | Proposition of inmemory cache implementation. |
| `Store2CachePollingScheduler.java` | trieda | implements `Serializable` | Poll target stores on a fixed delay basis and fill cache to avoid reaching TTL of key. |
| `Store2CachePollingWorker.java` | trieda | implements `Runnable`, `Serializable` | Working thread to poll and fetch data from store and copy to local cache. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
