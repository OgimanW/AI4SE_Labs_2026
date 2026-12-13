# AGENTS.md — `dragon-rider-store-guild-charter/src/main/java/org/dragonrider/commonsconf`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-guild-charter](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **commonsconf**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.commonsconf` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonCharter.java` | trieda | extends `AbstractConfiguration` | Bridge from `PropertyStore` to commons configuration `Configuration`. |
| `PropertyStoreGuildCharter.java` | trieda | extends `AbstractPropertyStore` | Create `PropertyStore` from commons-conf. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-guild-charter -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
