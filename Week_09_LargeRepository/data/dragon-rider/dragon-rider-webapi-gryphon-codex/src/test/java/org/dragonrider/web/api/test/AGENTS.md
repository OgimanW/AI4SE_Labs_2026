# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [test](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [web](../../AGENTS.md) › [api](../AGENTS.md) › **test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.web.api.test`.

## Podpriečinky

- [`embedded/`](embedded/AGENTS.md) — Testy v balíčku `org.dragonrider.web.api.test.embedded`.
- [`filter/`](filter/AGENTS.md) — Testy v balíčku `org.dragonrider.web.api.test.filter` – servletové / JAX-RS filtre.
- [`it/`](it/AGENTS.md) — Testy v balíčku `org.dragonrider.web.api.test.it` – integračné testy (typicky vyžadujú bežiaci externý systém).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ApiKeyBeanTest.java` | trieda | — | (1× `@Test`) |
| `Base64EncodingTest.java` | trieda | — | Encoder to test basic authentication. (1× `@Test`) |
| `JacksonMarshallingTest.java` | trieda | — | (1× `@Test`) |
| `SampleDragonRiderJersey2Application.java` | trieda | extends `DragonRiderApiApplicationGryphonCodex` | Sample application for tests. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
