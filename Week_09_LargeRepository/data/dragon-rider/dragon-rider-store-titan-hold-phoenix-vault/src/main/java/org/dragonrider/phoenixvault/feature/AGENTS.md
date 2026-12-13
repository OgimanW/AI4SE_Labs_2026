# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/feature`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-titan-hold-phoenix-vault](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [phoenixvault](../AGENTS.md) › **feature**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.phoenixvault.feature` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `FeaturePhoenixVaultClient.java` | trieda | extends `PhoenixVaultClient` | — |
| `FeaturePhoenixVaultMapper.java` | trieda | implements `FeatureMapper` | Implementation of `FeatureMapper` for DynamoDB store |
| `RelicVaultPhoenixVault.java` | trieda | extends `AbstractRelicVault` | Implementation of `org.dragonrider.core.RelicVault` using Amazon DynamoDB. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
