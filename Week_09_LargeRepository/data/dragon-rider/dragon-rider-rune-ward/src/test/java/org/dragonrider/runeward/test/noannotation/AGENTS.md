# AGENTS.md — `dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/noannotation`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [test](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [runeward](../../AGENTS.md) › [test](../AGENTS.md) › **noannotation**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.runeward.test.noannotation`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `GreetingService2.java` | rozhranie | — | — |
| `GreetingServiceEnglishImpl2.java` | trieda | implements `GreetingService2` | — |
| `GreetingServiceFrenchImpl2.java` | trieda | implements `GreetingService2` | — |
| `GreetingServiceGermanImpl.java` | trieda | implements `GreetingService2` | — |
| `RuneWardWithoutAnnotationTest.java` | trieda | — | (3× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
