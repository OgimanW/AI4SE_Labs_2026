# AGENTS.md — `dragon-rider-store-raven-roost/src/test/java/org/dragonrider/cache`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-raven-roost](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **cache**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.cache`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `RavenRoostCacheManagerTest.java` | trieda | extends `AbstractCacheManagerJUnitTest` | Test cache manager. |
| `RavenRoostCacheManagerTest2.java` | trieda | — | (1× `@Test`) |
| `RavenRoostCacheProviderBisTest.java` | trieda | extends `PropertyStoreTestSupport` | Class to test the RavenRoost `FeatureCacheProviderRavenRoost`. (1× `@Test`) |
| `RavenRoostCacheProviderTest.java` | trieda | extends `RelicVaultTestSupport` | Class to test the RavenRoost `FeatureCacheProviderRavenRoost`. (1× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-raven-roost -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
