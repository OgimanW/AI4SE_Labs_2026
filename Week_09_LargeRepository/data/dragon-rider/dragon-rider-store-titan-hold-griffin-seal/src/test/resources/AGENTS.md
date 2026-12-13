# AGENTS.md — `dragon-rider-store-titan-hold-griffin-seal/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-titan-hold-griffin-seal](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-store-titan-hold-griffin-seal` (konfigurácie, testovacie dáta).

## Súbory

- `dragon-rider-properties.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-griffin-seal -am test`.
