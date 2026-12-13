# AGENTS.md — `dragon-rider-strategy-oracle-brew/src/test/resources/META-INF`

Cesta: [dragon-rider](../../../../../AGENTS.md) › [dragon-rider-strategy-oracle-brew](../../../../AGENTS.md) › [src](../../../AGENTS.md) › [test](../../AGENTS.md) › [resources](../AGENTS.md) › **META-INF**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Metadáta (`META-INF`) na classpath.

## Súbory

- `kmodule.xml` — Drools KIE modul.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-strategy-oracle-brew -am test`.
