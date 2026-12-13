# AGENTS.md — `dragon-rider-store-titan-vault/src/test/java/org/dragonrider/titanvault/test`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-titan-vault](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [titanvault](../AGENTS.md) › **test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.titanvault.test`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreTitanVaultTest.java` | trieda | extends `PropertyStoreTestSupport` | Class to TODO |
| `RelicVaultTitanVaultTest.java` | trieda | extends `RelicVaultTestSupport` | TitanVault Tests. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
