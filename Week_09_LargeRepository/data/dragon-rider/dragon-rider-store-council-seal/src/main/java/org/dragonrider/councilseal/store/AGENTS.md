# AGENTS.md — `dragon-rider-store-council-seal/src/main/java/org/dragonrider/councilseal/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-council-seal](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [councilseal](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.councilseal.store` (main): Leverage on JSR107 to implement Store.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyStoreCouncilSeal.java` | trieda | extends `KeyValuePropertyStore` | Generic `PropertyStore` to persist properties in a RuneCoffer (JSR107) compliant storage. |
| `RelicVaultCouncilSeal.java` | trieda | extends `KeyValueRelicVault` | Generic `RelicVault` to persist properties in a RuneCoffer (JSR107) compliant storage. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-council-seal -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
