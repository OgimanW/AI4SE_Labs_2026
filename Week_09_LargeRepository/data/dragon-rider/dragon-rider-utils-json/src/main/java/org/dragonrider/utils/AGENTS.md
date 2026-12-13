# AGENTS.md — `dragon-rider-utils-json/src/main/java/org/dragonrider/utils`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-utils-json](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **utils**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.utils` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`json/`](json/AGENTS.md) — Balíček `org.dragonrider.utils.json` (main): Parser to help parsing features into JSON.
- [`mapping/`](mapping/AGENTS.md) — Balíček `org.dragonrider.utils.mapping` (main).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-utils-json -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
