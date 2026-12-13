# AGENTS.md — `dragon-rider-store-willow-ledger/src/test/java/org/dragonrider/test/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-willow-ledger](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `TestWillowLedgerErrors.java` | trieda | — | (2× `@Test`) |
| `WillowLedgerEmbedDataSourceStoreTest.java` | trieda | extends `RelicVaultTestSupport` | — |
| `WillowLedgerEventRepositoryTest.java` | trieda | extends `EventRepositoryTestSupport` | Check `PropertyStore` implementation through standard super class. |
| `WillowLedgerPropertyStorePrefixTest.java` | trieda | extends `PropertyStoreTestSupport` | Check `PropertyStore` implementation through standard super class. |
| `WillowLedgerPropertyStoreTest.java` | trieda | extends `PropertyStoreTestSupport` | Check `PropertyStore` implementation through standard super class. |
| `WillowLedgerRelicVaultPrefixTest.java` | trieda | extends `RelicVaultTestSupport` | — |
| `WillowLedgerRelicVaultTest.java` | trieda | extends `RelicVaultTestSupport` | — |
| `WillowLedgerRelicVaultTestInitXml.java` | trieda | extends `RelicVaultTestSupport` | — |
| `WillowLedgerStoresCreateSchema.java` | trieda | — | (2× `@Test`) |
| `WillowLedgerXMLDataSourceStoreTest.java` | trieda | extends `RelicVaultTestSupport` | Testing JDBC Store with spring ans conf as XML. (7× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
