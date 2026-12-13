# AGENTS.md — `dragon-rider-store-willow-ledger/src/main/java/org/dragonrider/willowledger`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-willow-ledger](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **willowledger**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.willowledger` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.willowledger.store` (main): Implementation of RelicVault to persist data into RDBMS through JDBC

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
