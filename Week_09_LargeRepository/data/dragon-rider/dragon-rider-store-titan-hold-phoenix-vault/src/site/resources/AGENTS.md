# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault/src/site/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-titan-hold-phoenix-vault](../../../AGENTS.md) › [src](../../AGENTS.md) › [site](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Podklady Maven site dokumentácie modulu `dragon-rider-store-titan-hold-phoenix-vault`.

## Podpriečinky

- [`images/`](images/AGENTS.md) — Podklady Maven site dokumentácie modulu `dragon-rider-store-titan-hold-phoenix-vault`.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test`.
