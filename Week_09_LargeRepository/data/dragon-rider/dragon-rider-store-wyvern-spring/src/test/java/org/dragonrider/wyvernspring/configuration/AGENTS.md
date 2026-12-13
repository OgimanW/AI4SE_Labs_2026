# AGENTS.md — `dragon-rider-store-wyvern-spring/src/test/java/org/dragonrider/wyvernspring/configuration`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-wyvern-spring](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [wyvernspring](../AGENTS.md) › **configuration**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.wyvernspring.configuration`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ESConfigurationTest.java` | trieda | — | — |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-wyvern-spring -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
