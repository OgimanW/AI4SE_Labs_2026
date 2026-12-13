# AGENTS.md — `dragon-rider-store-sorceress-chronicle/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-sorceress-chronicle](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-store-sorceress-chronicle` (balia sa do JAR-u).

## Súbory

- `ddl-create.-cql.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-sorceress-chronicle -am test`.
