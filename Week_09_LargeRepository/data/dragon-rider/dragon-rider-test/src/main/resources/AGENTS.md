# AGENTS.md — `dragon-rider-test/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-test](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-test` (balia sa do JAR-u).

## Súbory

- `logback-test.xml` — Konfigurácia logovania (Logback).
- `logback.xml` — Konfigurácia logovania (Logback).
- `test-dragon-rider-features.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-test -am test`.
