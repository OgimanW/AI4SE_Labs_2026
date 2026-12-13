# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **web**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.web` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`api/`](api/AGENTS.md) — Balíček `org.dragonrider.web.api` (main): Implementation of REST API using Jersey 2x
- [`jersey2/`](jersey2/AGENTS.md) — Medzistupeň balíčka `org.dragonrider.web.jersey2` (main) – obsahuje len podbalíčky.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
