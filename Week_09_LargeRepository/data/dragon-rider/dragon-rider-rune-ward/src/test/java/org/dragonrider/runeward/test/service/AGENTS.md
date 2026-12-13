# AGENTS.md — `dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test/service`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [test](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [runeward](../../AGENTS.md) › [test](../AGENTS.md) › **service**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.runeward.test.service`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `FlippingRepositoryEnglish.java` | trieda | implements `FlippingRepositoryStereotype` | — |
| `FlippingRepositoryFrench.java` | trieda | implements `FlippingRepositoryStereotype` | — |
| `FlippingRepositoryStereotype.java` | rozhranie | — | — |
| `FlippingRepositoryTest.java` | trieda | — | (1× `@Test`) |
| `FlippingServiceEnglish.java` | trieda | implements `FlippingServiceStereotype` | — |
| `FlippingServiceFrench.java` | trieda | implements `FlippingServiceStereotype` | — |
| `FlippingServiceStereotype.java` | rozhranie | — | — |
| `FlippingServiceTest.java` | trieda | — | (1× `@Test`) |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
