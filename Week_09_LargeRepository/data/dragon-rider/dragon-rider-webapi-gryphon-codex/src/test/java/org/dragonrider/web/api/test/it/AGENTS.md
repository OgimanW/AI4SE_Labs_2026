# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it`

Cesta: [dragon-rider](../../../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../../../AGENTS.md) › [src](../../../../../../../../AGENTS.md) › [test](../../../../../../../AGENTS.md) › [java](../../../../../../AGENTS.md) › [org](../../../../../AGENTS.md) › [dragonrider](../../../../AGENTS.md) › [web](../../../AGENTS.md) › [api](../../AGENTS.md) › [test](../AGENTS.md) › **it**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.web.api.test.it` – integračné testy (typicky vyžadujú bežiaci externý systém).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractWebResourceTestIT.java` | abstraktná trieda | extends `JerseyTest` | Superclass for testing web resources. |
| `DRAGONRIDERResource2TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Test core web resources /dragonrider (7× `@Test`) |
| `FeatureResource2DeleteTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Integration test for resources `FeatureResource`. (2× `@Test`) |
| `FeatureResource2GetTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Integration test for resources `FeatureResource`. (2× `@Test`) |
| `FeatureResource2PostTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Integration test for resources `FeatureResource`. (14× `@Test`) |
| `FeatureResource2PutCreateTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Externalisation of PUT REQUEST. (1× `@Test`) |
| `FeatureResource2PutUpdateAuth1TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Externalisation of PUT REQUEST. (1× `@Test`) |
| `FeatureResource2PutUpdateAuth2TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Externalisation of PUT REQUEST. (1× `@Test`) |
| `FeatureResource2PutUpdateGroup1TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Externalisation of PUT REQUEST. (1× `@Test`) |
| `FeatureResource2PutUpdateGroup2TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Externalisation of PUT REQUEST. (1× `@Test`) |
| `FeaturesResource2TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Integration test for "/features" (readAll) resource. (1× `@Test`) |
| `GroupResourceTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Unit testing of resource Groups/group (6× `@Test`) |
| `GroupsResourceGetTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Unit testing of resource 'Groups' (1× `@Test`) |
| `RelicVaultResource2TestIT.java` | trieda | extends `AbstractWebResourceTestIT` | (1× `@Test`) |
| `SecuredDRAGONRIDERResourceTestIT.java` | trieda | extends `AbstractWebResourceTestIT` | Force security through API KEY and check. (9× `@Test`) |
| `SecuredJersey2Application.java` | trieda | extends `DragonRiderApiApplicationGryphonCodex` | — |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.
- Integračné testy – môžu vyžadovať bežiaci externý server; pri lokálnom behu ich prípadne preskoč.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
