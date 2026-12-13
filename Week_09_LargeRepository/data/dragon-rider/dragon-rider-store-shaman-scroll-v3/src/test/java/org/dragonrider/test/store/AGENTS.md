# AGENTS.md — `dragon-rider-store-shaman-scroll-v3/src/test/java/org/dragonrider/test/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-shaman-scroll-v3](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DBObjectBuilderTest.java` | trieda | — | (2× `@Test`) |
| `PropertyStoreMongoCollectionCore1Test.java` | trieda | extends `PropertyStoreTestSupport` | Unit testing of ShamanScroll Store. (1× `@Test`) |
| `RelicVaultMongoCollectionCore1Test.java` | trieda | extends `RelicVaultTestSupport` | Unit testing of ShamanScroll Store. (1× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
