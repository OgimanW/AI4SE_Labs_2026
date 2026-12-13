# AGENTS.md — `dragon-rider-store-ember-ledger/src/test/java/org/dragonrider/emberledger`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-ember-ledger](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **emberledger**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.emberledger`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreAsEmberLedgerInputTest.java` | trieda | — | Initialization of Archiaus with DRAGONRIDER as a Source. (1× `@Test`) |
| `PropertyStoreEmberLedgerCommonsConfTest.java` | trieda | extends `PropertyStoreTestSupport` | Initialized EmberLedger with a commons config (no dynamic config) (6× `@Test`) |
| `PropertyStoreEmberLedgerPolledSourceTest.java` | trieda | extends `PropertyStoreTestSupport` | Test Archiaus property store (with DragonCharterSource) (5× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-ember-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
