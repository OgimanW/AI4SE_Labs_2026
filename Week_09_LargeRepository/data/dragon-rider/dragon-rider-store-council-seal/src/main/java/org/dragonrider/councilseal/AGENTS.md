# AGENTS.md — `dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-council-seal](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **councilseal**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.councilseal` (main): Leverage on JSR107 to implement caches.

## Podpriečinky

- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.councilseal.store` (main): Leverage on JSR107 to implement Store.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `CouncilSealConnection.java` | trieda | implements `KeyValueDriver` | Wrapping connection to councilseal to use it in different classes. |
| `CouncilSealConstants.java` | trieda | — | Set of keys to register dragonrider into Consul registry. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-council-seal -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
