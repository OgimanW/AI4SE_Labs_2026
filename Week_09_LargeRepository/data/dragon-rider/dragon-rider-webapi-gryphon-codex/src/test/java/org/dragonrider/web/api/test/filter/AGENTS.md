# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/filter`

Cesta: [dragon-rider](../../../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../../../AGENTS.md) › [src](../../../../../../../../AGENTS.md) › [test](../../../../../../../AGENTS.md) › [java](../../../../../../AGENTS.md) › [org](../../../../../AGENTS.md) › [dragonrider](../../../../AGENTS.md) › [web](../../../AGENTS.md) › [api](../../AGENTS.md) › [test](../AGENTS.md) › **filter**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.web.api.test.filter` – servletové / JAX-RS filtre.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ApiKeyValidatorFilterTest.java` | trieda | — | (6× `@Test`) |
| `MockResourceClass.java` | trieda | — | Sample Resource to test JSR 250. |
| `SecurityAuthenticationFilterTest.java` | trieda | — | (7× `@Test`) |
| `SecurityAuthorizationFilterTest.java` | trieda | — | (6× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
