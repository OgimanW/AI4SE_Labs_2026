# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **api**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api` (main): Implementation of REST API using Jersey 2x

## Podpriečinky

- [`filter/`](filter/AGENTS.md) — Balíček `org.dragonrider.web.api.filter` (main) – servletové / JAX-RS filtre.
- [`security/`](security/AGENTS.md) — Balíček `org.dragonrider.web.api.security` (main) – bezpečnosť a autorizácia.
- [`utils/`](utils/AGENTS.md) — Balíček `org.dragonrider.web.api.utils` (main) – pomocné triedy.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderApiApplicationGryphonCodex.java` | abstraktná trieda | extends `ResourceConfig` | Parent class to provide DRAGONRIDER REST API using GryphonCodex. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
