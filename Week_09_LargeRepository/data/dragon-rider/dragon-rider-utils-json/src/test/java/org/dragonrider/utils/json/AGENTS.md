# AGENTS.md — `dragon-rider-utils-json/src/test/java/org/dragonrider/utils/json`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-utils-json](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [utils](../AGENTS.md) › **json**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.utils.json`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `CustomObjectMapperTest.java` | trieda | — | (1× `@Test`) |
| `EventJsonParserTest.java` | trieda | — | (7× `@Test`) |
| `FeatureJsonParserTest.java` | trieda | — | (9× `@Test`) |
| `PropertyJsonParserTest.java` | trieda | — | (4× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-utils-json -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
