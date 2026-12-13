# AGENTS.md — `dragon-rider-rune-ward/src/main/resources/META-INF`

Cesta: [dragon-rider](../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../AGENTS.md) › [src](../../../AGENTS.md) › [main](../../AGENTS.md) › [resources](../AGENTS.md) › **META-INF**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Metadáta (`META-INF`) na classpath.

## Súbory

- `spring.handlers` — Registrácia vlastného Spring XML namespace (mapuje URI na handler/XSD).
- `spring.schemas` — Registrácia vlastného Spring XML namespace (mapuje URI na handler/XSD).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test`.
