# AGENTS.md — `dragon-rider-citadel-watch/src/test/java/org/dragonrider/citadelwatch/client`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-citadel-watch](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [citadelwatch](../AGENTS.md) › **client**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.citadelwatch.client`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositoryCitadelWatchClientTest.java` | trieda | — | (1× `@Test`) |
| `PropertyStoreCitadelWatchClientTest.java` | trieda | — | (1× `@Test`) |
| `RelicVaultCitadelWatchClientTest.java` | trieda | — | (1× `@Test`) |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-citadel-watch -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
