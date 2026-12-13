# AGENTS.md — `dragon-rider-store-knot-weaver/src/test/java/org/dragonrider/knotweaver`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-knot-weaver](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **knotweaver**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.knotweaver`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `KnotWeaverMapperTest.java` | trieda | — | (4× `@Test`) |
| `PropertyStoreKnotWeaverTest.java` | trieda | extends `PropertyStoreTestSupport` | Unit testing of property with KnotWeaver. (1× `@Test`) |
| `RelicVaultKnotWeaverLimitTest.java` | trieda | — | (4× `@Test`) |
| `RelicVaultKnotWeaverSchemaTest.java` | trieda | — | (1× `@Test`) |
| `RelicVaultKnotWeaverTest.java` | trieda | extends `RelicVaultTestSupport` | Unit Testing for KnotWeaver store. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-knot-weaver -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
