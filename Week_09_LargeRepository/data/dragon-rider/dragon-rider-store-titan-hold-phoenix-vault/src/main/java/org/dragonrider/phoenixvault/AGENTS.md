# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault/src/main/java/org/dragonrider/phoenixvault`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-titan-hold-phoenix-vault](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **phoenixvault**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.phoenixvault` (main).

## Podpriečinky

- [`feature/`](feature/AGENTS.md) — Balíček `org.dragonrider.phoenixvault.feature` (main).
- [`property/`](property/AGENTS.md) — Balíček `org.dragonrider.phoenixvault.property` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `PhoenixVaultClient.java` | abstraktná trieda | — | — |
| `PhoenixVaultConstants.java` | rozhranie | — | — |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
