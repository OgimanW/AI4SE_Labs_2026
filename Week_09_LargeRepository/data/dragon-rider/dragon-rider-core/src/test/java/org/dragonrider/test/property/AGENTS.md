# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test/property`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **property**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.property`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractPropertyStoreJunitTest.java` | abstraktná trieda | — | SuperClass to test stores within core project (39× `@Test`) |
| `CardinalPoint.java` | trieda | extends `Property` | — |
| `EstateLedgerErrorTest.java` | trieda | — | (9× `@Test`) |
| `EstateLedgerPrefixTest.java` | trieda | extends `AbstractPropertyStoreJunitTest` | Test for `EstateLedger`. |
| `EstateLedgerSchemaTest.java` | trieda | — | Check DB and create Schema. (1× `@Test`) |
| `EstateLedgerTest.java` | trieda | extends `AbstractPropertyStoreJunitTest` | Test for `EstateLedger`. (2× `@Test`) |
| `InMemoryPropertiesStoreTest.java` | trieda | extends `AbstractPropertyStoreJunitTest` | Test for `InMemoryPropertyStore`. (15× `@Test`) |
| `MultiValuedPropertyTest.java` | trieda | — | (6× `@Test`) |
| `PropertyFactoryTest.java` | trieda | — | (11× `@Test`) |
| `PropertyTest.java` | trieda | — | Basic testing of `EstateScroll`. (31× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
