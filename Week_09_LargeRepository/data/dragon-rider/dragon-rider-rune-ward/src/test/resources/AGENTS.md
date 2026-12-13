# AGENTS.md — `dragon-rider-rune-ward/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-rune-ward` (konfigurácie, testovacie dáta).

## Súbory

- `applicationContext-dragon-rider-placeholder.xml` — Spring XML aplikačný kontext.
- `applicationContext-dragon-rider-rune-ward-test.xml` — Spring XML aplikačný kontext.
- `applicationContext-no-annotation.xml` — Spring XML aplikačný kontext.
- `dragon-rider-test.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `springctx-dragonridertags-1.xml` — Spring XML aplikačný kontext.
- `springctx-dragonridertags-2.xml` — Spring XML aplikačný kontext.
- `springctx-dragonridertags-3.xml` — Spring XML aplikačný kontext.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test`.
