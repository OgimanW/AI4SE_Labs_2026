# AGENTS.md — `dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/document`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-dragon-hoard](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [dragonhoard](../AGENTS.md) › **document**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.dragonhoard.document` (main) – dokumentové modely pre úložisko.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonHoardEvent.java` | trieda | extends `DragonHoardDocument` | — |
| `DragonHoardFeature.java` | trieda | extends `DragonHoardDocument` | — |
| `DragonHoardProperty.java` | trieda | extends `DragonHoardDocument` | — |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-dragon-hoard -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
