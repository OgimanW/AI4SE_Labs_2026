# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/filter`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [main](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [web](../../AGENTS.md) › [api](../AGENTS.md) › **filter**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api.filter` (main) – servletové / JAX-RS filtre.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `ApiKey.java` | trieda | — | POJO use to valid identies. |
| `ApiKeyValidatorFilter.java` | trieda | implements `ContainerRequestFilter` | Filter request if not identified by API Key. |
| `JerseyApplicationEventListener.java` | trieda | implements `ApplicationEventListener` | Logger for operations performed on the Jersey Application. |
| `JerseyRequestEventListener.java` | trieda | implements `RequestEventListener` | Event Listener for each request. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
