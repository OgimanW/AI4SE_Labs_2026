# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault/property`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-titan-hold-phoenix-vault](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [phoenixvault](../AGENTS.md) › **property**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.phoenixvault.property` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PropertyPhoenixVaultClient.java` | trieda | extends `PhoenixVaultClient` | — |
| `PropertyPhoenixVaultMapper.java` | trieda | implements `PropertyMapper` | Implementation of `PropertyMapper` for DynamoDB store |
| `PropertyStorePhoenixVault.java` | trieda | extends `AbstractPropertyStore` | Implementation of `org.dragonrider.property.store.PropertyStore` using Amazon DynamoDB. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
