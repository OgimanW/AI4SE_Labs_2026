# AGENTS.md — `dragon-rider-store-guild-charter/src/test/java/org/dragonrider/commonsconf`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-guild-charter](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **commonsconf**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.commonsconf`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonCharterTest.java` | trieda | — | Test implementatiton of `Configuration` relying on DRAGONRIDER `PropertyStore`. (45× `@Test`) |
| `GuildCharterWithPropertyStoreTest.java` | trieda | — | DragonCharter could be used to inject properties into commons config. (1× `@Test`) |
| `PropertyStoreGuildCharterTest.java` | trieda | extends `PropertyStoreTestSupport` | Initialize store for commons config. (6× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-guild-charter -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
