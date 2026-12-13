# AGENTS.md — `dragon-rider-store-sorceress-chronicle/src/test/java/org/dragonrider/sorceresschronicle`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-sorceress-chronicle](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **sorceresschronicle**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.sorceresschronicle`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositorySorceressChronicleTest.java` | trieda | extends `EventRepositoryTestSupport` | Test For `EventRepository` to work with SorceressChronicle `EventRepositorySorceressChronicle`. (1× `@Test`) |
| `PropertyStoreSorceressChronicleTest.java` | trieda | extends `PropertyStoreTestSupport` | Test for property store. (1× `@Test`) |
| `RelicVaultSorceressChronicleTest.java` | trieda | extends `RelicVaultTestSupport` | Unit test of `RelicVault` for SorceressChronicle. (1× `@Test`) |
| `SorceressChronicleTest.java` | trieda | — | Dummy tests t work with sorceresschronicle. (9× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-sorceress-chronicle -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
