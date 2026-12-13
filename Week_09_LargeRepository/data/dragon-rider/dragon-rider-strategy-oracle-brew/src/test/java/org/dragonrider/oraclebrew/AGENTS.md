# AGENTS.md — `dragon-rider-strategy-oracle-brew/src/test/java/org/dragonrider/oraclebrew`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-strategy-oracle-brew](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **oraclebrew**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.oraclebrew`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderOracleBrewDRLFilesProgrammatic.java` | trieda | — | Externalize the flipping strategy into (1× `@Test`) |
| `DragonRiderOracleBrewDRLFilesXml.java` | trieda | — | Externalize the flipping strategy into (1× `@Test`) |
| `DragonRiderOracleBrewKBaseProgrammatic.java` | trieda | — | Externalize the flipping strategy into (1× `@Test`) |
| `DragonRiderOracleBrewKBaseXml.java` | trieda | — | Externalize the flipping strategy into (1× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-strategy-oracle-brew -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
