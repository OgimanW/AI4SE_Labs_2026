# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test/audit`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **audit**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.audit`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractEventRepositoryTest.java` | abstraktná trieda | — | Superclass to test `EventRepository`. (16× `@Test`) |
| `AuditBeanTest.java` | trieda | — | Use bean Accessors to raise test coverage. (9× `@Test`) |
| `EventWorkerTest.java` | trieda | — | (4× `@Test`) |
| `InMemoryEventRepositoryTest.java` | trieda | extends `AbstractEventRepositoryTest` | Test for publisher and InMemory Event repository. |
| `PropertyStoreAuditProxyTest.java` | trieda | extends `AbstractPropertyStoreJunitTest` | (1× `@Test`) |
| `RelicVaultAuditProxyTest.java` | trieda | extends `CoreRelicVaultTestSupport` | (2× `@Test`) |
| `SettlementLedgerSchemaTest.java` | trieda | — | Check DB and create Schema. (1× `@Test`) |
| `SettlementLedgerTest.java` | trieda | extends `AbstractEventRepositoryTest` | Unit testing of JDBC implementation of `EventRepository`. |
| `SettlementLedgerWithSchema.java` | trieda | — | (1× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
