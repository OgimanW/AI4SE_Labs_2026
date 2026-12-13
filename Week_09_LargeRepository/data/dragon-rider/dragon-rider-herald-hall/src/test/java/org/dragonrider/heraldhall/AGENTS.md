# AGENTS.md — `dragon-rider-herald-hall/src/test/java/org/dragonrider/heraldhall`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-herald-hall](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **heraldhall**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.heraldhall`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractCommandLineTest.java` | abstraktná trieda | — | — |
| `AnsiTerminalTest.java` | trieda | — | (8× `@Test`) |
| `ParserTest.java` | trieda | — | (1× `@Test`) |
| `TestConnected.java` | trieda | extends `AbstractCommandLineTest` | (3× `@Test`) |
| `TestNotConnected.java` | trieda | extends `AbstractCommandLineTest` | Test for command line interface. (9× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-herald-hall -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
