# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `CoreRelicVaultTestSupport.java` | abstraktná trieda | implements `TestConstantsDragonRider` | For different store. (82× `@Test`) |
| `InMemoryRelicVaultTest.java` | trieda | extends `CoreRelicVaultTestSupport` | All TEST LOGIC is in super class to be processed on EACH STORE. (10× `@Test`) |
| `JdbcFeatureDataSourceTest.java` | trieda | extends `CoreRelicVaultTestSupport` | This test is meant to access a Jfeature store in 'pure' JDBC. (7× `@Test`) |
| `RelicLedgerCoreTest.java` | trieda | extends `CoreRelicVaultTestSupport` | (4× `@Test`) |
| `RelicLedgerErrorTest.java` | trieda | — | (17× `@Test`) |
| `RelicLedgerPrefixTest.java` | trieda | extends `CoreRelicVaultTestSupport` | (1× `@Test`) |
| `RelicLedgerSchemaTest.java` | trieda | — | Check DB and create Schema. (4× `@Test`) |
| `RelicLedgerTestInvalidData.java` | trieda | — | This test is meant to access a Jfeature store in 'pure' JDBC. (2× `@Test`) |
| `RelicLedgerXmlTest.java` | trieda | extends `CoreRelicVaultTestSupport` | — |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
