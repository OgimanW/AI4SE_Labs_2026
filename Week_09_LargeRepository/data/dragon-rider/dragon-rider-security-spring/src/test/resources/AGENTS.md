# AGENTS.md — `dragon-rider-security-spring/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-security-spring](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-security-spring` (konfigurácie, testovacie dáta).

## Súbory

- `applicationContext-dragon-rider-security.xml` — Spring XML aplikačný kontext.
- `logback.xml` — Konfigurácia logovania (Logback).
- `test-dragon-rider-security-spring.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-security-spring -am test`.
