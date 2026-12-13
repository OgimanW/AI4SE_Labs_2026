# AGENTS.md — `dragon-rider-webapi/src/main/java/org/dragonrider/web/api`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-webapi](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **api**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.api` (main): Implementation of REST API using Jersey.

## Podpriečinky

- [`resources/`](resources/AGENTS.md) — Balíček `org.dragonrider.web.api.resources` (main): REST Resources of the API
- [`security/`](security/AGENTS.md) — Balíček `org.dragonrider.web.api.security` (main): Work with security.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderJacksonMapper.java` | trieda | extends `DragonRiderCustomObjectMapper`; implements `ContextResolver` | Customize serializer. |
| `DragonRiderSwaggerConfiguration.java` | trieda | — | Swagger configuration is shared between different JAXRS implementations. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
