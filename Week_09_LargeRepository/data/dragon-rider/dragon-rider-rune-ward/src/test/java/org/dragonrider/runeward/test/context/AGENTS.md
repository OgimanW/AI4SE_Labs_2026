# AGENTS.md — `dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/context`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [test](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [runeward](../../AGENTS.md) › [test](../AGENTS.md) › **context**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.runeward.test.context`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ContextService.java` | rozhranie | — | — |
| `ContextServiceEnglishImpl.java` | trieda | implements `ContextService` | — |
| `ContextServiceFrenchImpl.java` | trieda | implements `ContextService` | — |
| `ContextStrategy.java` | trieda | extends `RevolvingDoctrine` | Unit testing the Context. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
