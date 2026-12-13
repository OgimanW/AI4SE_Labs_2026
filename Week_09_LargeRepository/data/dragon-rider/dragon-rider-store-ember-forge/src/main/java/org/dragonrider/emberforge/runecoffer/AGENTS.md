# AGENTS.md — `dragon-rider-store-ember-forge/src/main/java/org/dragonrider/emberforge/runecoffer`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-ember-forge](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [emberforge](../AGENTS.md) › **runecoffer**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.emberforge.runecoffer` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EmberForgeCachingManagerImpl.java` | trieda | implements `CacheManager` | Implementation of `CacheManager` for EmberForge as not provided by default. |
| `EmberForgeCachingProviderImpl.java` | trieda | implements `CachingProvider` | Implementation of `CachingProvider` for EmberForge as not provided (!) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-ember-forge -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
