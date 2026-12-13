# AGENTS.md — `dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/security`

Cesta: [dragon-rider](../../../../../../../../../AGENTS.md) › [dragon-rider-webapi-gryphon-codex](../../../../../../../../AGENTS.md) › [src](../../../../../../../AGENTS.md) › [main](../../../../../../AGENTS.md) › [java](../../../../../AGENTS.md) › [org](../../../../AGENTS.md) › [dragonrider](../../../AGENTS.md) › [web](../../AGENTS.md) › [api](../AGENTS.md) › **security**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api.security` (main) – bezpečnosť a autorizácia.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DRAGONRIDERSecurityContextAuthenticationManager.java` | trieda | extends `AbstractAuthorizationManager` | Implementation of Manager to base permissions on incoming user. |
| `DragonRiderAuthenticationFilter.java` | trieda | implements `ContainerRequestFilter` | Filter to get security. |
| `DragonRiderAuthorizationFilter.java` | trieda | implements `ContainerRequestFilter` | Filter to get security. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
