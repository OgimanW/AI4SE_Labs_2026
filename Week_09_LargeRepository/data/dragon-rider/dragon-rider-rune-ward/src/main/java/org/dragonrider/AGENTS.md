# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [java](../../AGENTS.md) › [org](../AGENTS.md) › **dragonrider**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`runeward/`](runeward/AGENTS.md) — Balíček `org.dragonrider.runeward` (main): Provide capability to switch through Aspect Orienting Programming (A.O.P)
- [`spring/`](spring/AGENTS.md) — Medzistupeň balíčka `org.dragonrider.spring` (main) – obsahuje len podbalíčky.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
