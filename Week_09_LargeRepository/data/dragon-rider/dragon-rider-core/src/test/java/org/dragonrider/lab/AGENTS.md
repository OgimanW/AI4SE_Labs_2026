# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/lab`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **lab**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.lab`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ConditionalProperty.java` | abstraktná trieda | extends `Property` | — |
| `PropertyEvaluationStrategy.java` | rozhranie | — | — |
| `PropertyExecutionContext.java` | trieda | — | — |
| `PropertyFeature.java` | trieda | extends `Property` | `Feature` could be embedded into a property to leverage on property store. |
| `RelicVaultOverPropertyStore.java` | trieda | extends `AbstractRelicVault` | Leverage on `PropertyStore` to handle features. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
