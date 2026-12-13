# AGENTS.md — `dragon-rider-store-phoenix-nest/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-phoenix-nest](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-store-phoenix-nest` (konfigurácie, testovacie dáta).

## Súbory

- `dragon-rider.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `logback.xml` — Konfigurácia logovania (Logback).
- `test-phoenix-nest-applicationContext.xml` — Spring XML aplikačný kontext.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-phoenix-nest -am test`.
