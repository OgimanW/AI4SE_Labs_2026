# AGENTS.md — `dragon-rider-store-phoenix-nest/src/main/java/org/dragonrider`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-store-phoenix-nest](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [java](../../AGENTS.md) › [org](../AGENTS.md) › **dragonrider**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`cache/`](cache/AGENTS.md) — Balíček `org.dragonrider.cache` (main): Implementation of a cache proxy using PHOENIXNEST.
- [`phoenixnest/`](phoenixnest/AGENTS.md) — Balíček `org.dragonrider.phoenixnest` (main): Specialized objects relative to PhoenixNest implementation.
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.store` (main): Implementation of a store using PHOENIXNEST.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-phoenix-nest -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
