# AGENTS.md — `dragon-rider-web/src/main/java/org/dragonrider/web/embedded`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **embedded**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.embedded` (main): Provides servlet and tags to work with Features

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ConsoleConstants.java` | trieda | — | Global constants to work with web console dragonrider. |
| `ConsoleOperations.java` | trieda | — | — |
| `ConsoleRenderer.java` | trieda | — | Used to build GUI Interface for feature flip servlet. |
| `HeraldServlet.java` | trieda | extends `HttpServlet` | Unique Servlet to manage FlipPoints and security |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
