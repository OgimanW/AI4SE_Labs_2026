# AGENTS.md — `dragon-rider-web/src/main/java/org/dragonrider/web`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **web**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web` (main): Dedicated servlet to put DRAGONRIDER in session

## Podpriečinky

- [`bean/`](bean/AGENTS.md) — Balíček `org.dragonrider.web.bean` (main).
- [`console/`](console/AGENTS.md) — Balíček `org.dragonrider.web.console` (main).
- [`controller/`](controller/AGENTS.md) — Balíček `org.dragonrider.web.controller` (main) – webové kontroléry.
- [`embedded/`](embedded/AGENTS.md) — Balíček `org.dragonrider.web.embedded` (main): Provides servlet and tags to work with Features
- [`taglib/`](taglib/AGENTS.md) — Balíček `org.dragonrider.web.taglib` (main): Collection of tags to check feature
- [`thymeleaf/`](thymeleaf/AGENTS.md) — Balíček `org.dragonrider.web.thymeleaf` (main).
- [`utils/`](utils/AGENTS.md) — Balíček `org.dragonrider.web.utils` (main) – pomocné triedy.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderDispatcherServlet.java` | trieda | extends `DragonRiderServlet` | Unique Servlet to manage FlipPoints and security |
| `DragonRiderServlet.java` | trieda | extends `HttpServlet` | Servlet initialisation to put DRAGONRIDER in HTTP Session. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
