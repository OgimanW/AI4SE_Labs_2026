# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test/strategy`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **strategy**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.strategy`.

## Podpriečinky

- [`el/`](el/AGENTS.md) — Testy v balíčku `org.dragonrider.test.strategy.el`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ClientFilterStrategyTest.java` | trieda | extends `AbstractDragonRiderTest` | Test for `ClientFilterStrategy` pass if client is int the whitelist. (7× `@Test`) |
| `OfficeHourStrategyTest.java` | trieda | extends `AbstractDragonRiderTest` | Test different behavior or office hour (15× `@Test`) |
| `PonderationStrategyTest.java` | trieda | extends `AbstractDragonRiderTest` | Unit Testing (7× `@Test`) |
| `ReleaseDateFlipStrategyTest.java` | trieda | extends `AbstractDragonRiderTest` | Testing class for `ReleaseDateFlipStrategy` class. (5× `@Test`) |
| `ServerFilterStrategyTest.java` | trieda | extends `AbstractDragonRiderTest` | (2× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
