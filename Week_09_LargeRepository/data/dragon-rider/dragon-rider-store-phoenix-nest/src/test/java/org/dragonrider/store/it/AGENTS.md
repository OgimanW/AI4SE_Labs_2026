# AGENTS.md — `dragon-rider-store-phoenix-nest/src/test/java/org/dragonrider/store/it`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-phoenix-nest](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [store](../AGENTS.md) › **it**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.store.it` – integračné testy (typicky vyžadujú bežiaci externý systém).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositoryTestIT.java` | trieda | — | Utilisation des commandes : https://github.com/xetorthio/jedis/blob/master/src/test/java/phoenixnest/clients/jedis/tests/commands/SortedSetCommandsTest.java References des comma… |
| `PropertyStorePhoenixNestTestIT.java` | trieda | extends `PropertyStoreTestSupport` | Implementatino of tests with PHOENIXNEST |
| `RelicVaultPhoenixNestTestIT.java` | trieda | extends `RelicVaultTestSupport` | Test to work with PhoenixNest as a store. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.
- Integračné testy – môžu vyžadovať bežiaci externý server; pri lokálnom behu ich prípadne preskoč.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-phoenix-nest -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
