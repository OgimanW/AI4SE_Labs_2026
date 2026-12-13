# AGENTS.md — `dragon-rider-store-council-seal/src/test/java/org/dragonrider/cache/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-council-seal](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [cache](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.cache.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Podpriečinky

- [`it/`](it/AGENTS.md) — Testy v balíčku `org.dragonrider.cache.store.it` – integračné testy (typicky vyžadujú bežiaci externý systém).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreCouncilSealEmbeddedTest.java` | trieda | extends `PropertyStoreTestSupport` | Test to work with PhoenixNest as a store. |
| `RelicVaultCouncilSealEmbeddedTest.java` | trieda | extends `RelicVaultTestSupport` | Test to work with Consul as a store. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-council-seal -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
