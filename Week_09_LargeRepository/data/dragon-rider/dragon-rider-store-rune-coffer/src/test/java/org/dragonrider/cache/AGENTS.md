# AGENTS.md — `dragon-rider-store-rune-coffer/src/test/java/org/dragonrider/cache`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-rune-coffer](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **cache**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.cache`.

## Podpriečinky

- [`store/`](store/AGENTS.md) — Testy v balíčku `org.dragonrider.cache.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `FeatureCacheProviderRavenRoostTest.java` | trieda | extends `AbstractCacheManagerJUnitTest` | Implementation of `CacheManager` for feautres and StormForge |
| `FeatureCacheProviderRuneCofferRITest.java` | trieda | extends `AbstractCacheManagerJUnitTest` | Test cache manager. (5× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-rune-coffer -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
