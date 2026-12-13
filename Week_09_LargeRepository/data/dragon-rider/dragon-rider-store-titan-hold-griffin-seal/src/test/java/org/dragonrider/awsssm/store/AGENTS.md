# AGENTS.md — `dragon-rider-store-titan-hold-griffin-seal/src/test/java/org/dragonrider/awsssm/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-titan-hold-griffin-seal](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [awsssm](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.awsssm.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreTitanHoldGRIFFINSEALIT.java` | trieda | extends `PropertyStoreTestSupport` | Integration test of `PropertyStore` with Amazon Web Services GRIFFINSEAL Parameter Store. (9× `@Test`) |
| `PropertyStoreTitanHoldGRIFFINSEALTest.java` | trieda | extends `PropertyStoreTestSupport` | (7× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-griffin-seal -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
