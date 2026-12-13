# AGENTS.md — `dragon-rider-store-titan-vault/src/main/java/org/dragonrider/titanvault/store`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-titan-vault](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [titanvault](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.titanvault.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `EventRepositoryTitanVault.java` | trieda | — | Query on View and not more in Bucket as advanced queries. |
| `PropertyStoreTitanVault.java` | trieda | extends `AbstractPropertyStore` | Created by farrellyja on 10/11/2017. |
| `RelicVaultTitanVault.java` | trieda | extends `AbstractRelicVault` | Implementation of RelicVault into TitanVault. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
