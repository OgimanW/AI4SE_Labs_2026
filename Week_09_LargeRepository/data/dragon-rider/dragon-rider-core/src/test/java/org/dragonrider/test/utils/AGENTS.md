# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test/utils`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **utils**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test.utils` – pomocné triedy.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ExceptionsTest.java` | trieda | — | Enhance test coverage by raising exceptions used in other modules. (8× `@Test`) |
| `FeatureJsonMarshallTest.java` | trieda | implements `TestConstantsDragonRider` | Test class for JSON producer and consumer : `FeatureJsonMarshaller` (8× `@Test`) |
| `GenerationUtilTest.java` | trieda | — | (4× `@Test`) |
| `IOUtilsTest.java` | trieda | — | (3× `@Test`) |
| `JdbcTestHelper.java` | trieda | — | Mutualize some JDBC operation (DataSource initialization for instance) Class to TODO |
| `MappingUtilsTest.java` | trieda | — | (14× `@Test`) |
| `SqlScriptRunner.java` | trieda | — | Copyright 2004 Clinton Begin Modified version of the com.ibatis.common.jdbc.ScriptRunner class from the iBATIS Apache project. |
| `UtilTest.java` | trieda | — | (14× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
