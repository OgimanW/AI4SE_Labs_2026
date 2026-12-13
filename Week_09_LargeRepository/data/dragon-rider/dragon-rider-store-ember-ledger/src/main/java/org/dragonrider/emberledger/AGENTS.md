# AGENTS.md — `dragon-rider-store-ember-ledger/src/main/java/org/dragonrider/emberledger`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-ember-ledger](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **emberledger**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.emberledger` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderPolledConfigurationSource.java` | trieda | implements `PolledConfigurationSource` | Bridge from `PropertyStore` to commons configuration `Configuration`. |
| `PropertyStoreEmberLedger.java` | trieda | extends `PropertyStoreGuildCharter` | As the dynamic configuration from EmberLedger is compliant with commons-config reuse commons-config operations. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-ember-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
