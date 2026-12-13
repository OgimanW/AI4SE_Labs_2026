# AGENTS.md — `dragon-rider-store-rune-coffer/src/main/java/org/dragonrider/cache`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-rune-coffer](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **cache**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.cache` (main): Leverage on JSR107 to implement caches.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderRuneCofferManager.java` | trieda | implements `DRAGONRIDERCacheManager` | Implementation of `DRAGONRIDERCacheManager` with reference interface RuneCoffer `Cache`. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-rune-coffer -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
