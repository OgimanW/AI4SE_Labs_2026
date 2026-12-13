# AGENTS.md — `dragon-rider-store-wyvern-spring/src/main/java/org/dragonrider/wyvernspring`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-wyvern-spring](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **wyvernspring**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.wyvernspring` (main).

## Podpriečinky

- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.wyvernspring.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `FeatureConverter.java` | trieda | implements `JsonSerializer`, `JsonDeserializer` | — |
| `PropertyConverter.java` | trieda | implements `JsonSerializer`, `JsonDeserializer` | — |
| `WyvernSpringConnection.java` | trieda | — | Poor design by clun, to be challenged !! |
| `WyvernSpringConnectionMode.java` | enum | — | — |
| `WyvernSpringConstants.java` | trieda | — | — |
| `WyvernSpringQueryBuilder.java` | trieda | — | Helper to create Jest queries. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-wyvern-spring -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
