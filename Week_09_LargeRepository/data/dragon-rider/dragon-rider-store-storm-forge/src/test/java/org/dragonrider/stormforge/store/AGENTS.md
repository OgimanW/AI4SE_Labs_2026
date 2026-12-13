# AGENTS.md — `dragon-rider-store-storm-forge/src/test/java/org/dragonrider/stormforge/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-storm-forge](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [stormforge](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.stormforge.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreStormForgeTest.java` | trieda | extends `PropertyStoreTestSupport` | Test to work with PhoenixNest as a store. |
| `RelicVaultStormForgeTest.java` | trieda | extends `RelicVaultTestSupport` | Test to work with PhoenixNest as a store. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-storm-forge -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
