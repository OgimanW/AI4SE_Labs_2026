# AGENTS.md — `dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-goblin-vault](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [goblinvault](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.goblinvault.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositoryGoblinVault.java` | trieda | extends `AbstractEventRepository` | Implementation of audit GOBLINVAULT. |
| `PropertyStoreGoblinVault.java` | trieda | extends `AbstractPropertyStore` | Implements of `PropertyStore` for Store GoblinVault |
| `RelicVaultGoblinVault.java` | trieda | extends `AbstractRelicVault` | Implementation of `RelicVault` to work with GOBLINVAULT. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-goblin-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
