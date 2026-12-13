# AGENTS.md — `dragon-rider-test/src/test/java/org/dragonrider/test/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-test](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractCacheManagerTest.java` | trieda | — | Enhance code coverage in limit use cases. (4× `@Test`) |
| `InMemoryEventStoreTest.java` | trieda | extends `EventRepositoryTestSupport` | Sample test to illustrate usage of event repository |
| `InMemoryFeatureCache.java` | trieda | extends `AbstractCacheManagerJUnitTest` | Test for cache manager in memory. |
| `InMemoryPropertyStoreTest.java` | trieda | extends `PropertyStoreTestSupport` | (15× `@Test`) |
| `InMemoryRelicVaultTest.java` | trieda | extends `RelicVaultTestSupport` | All TEST LOGIC is in super class to be processed on EACH STORE. (3× `@Test`) |
| `MockPropertyStore.java` | trieda | implements `PropertyStore` | Mock implementation of `PropertyStore` |
| `MockRelicVault.java` | trieda | implements `RelicVault` | Mock implementation of `RelicVault` to make tests. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-test -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
