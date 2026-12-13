# AGENTS.md — `dragon-rider-core/src/main/java/org`

Cesta: [dragon-rider](../../../../../AGENTS.md) › [dragon-rider-core](../../../../AGENTS.md) › [src](../../../AGENTS.md) › [main](../../AGENTS.md) › [java](../AGENTS.md) › **org**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`dragonrider/`](dragonrider/AGENTS.md) — Balíček `org.dragonrider` (main): Main classes to use and administrate Features and Properties.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
