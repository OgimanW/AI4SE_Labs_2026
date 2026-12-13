# AGENTS.md — `dragon-rider-store-spring-sky-charter/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-spring-sky-charter](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-store-spring-sky-charter` (balia sa do JAR-u).

## Podpriečinky

- [`META-INF/`](META-INF/AGENTS.md) — Metadáta (`META-INF`) na classpath.

## Súbory

- `application.properties` — Properties konfigurácia.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-spring-sky-charter -am test`.
