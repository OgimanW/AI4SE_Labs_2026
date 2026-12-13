# AGENTS.md — `dragon-rider-rune-ward/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-rune-ward` (balia sa do JAR-u).

## Podpriečinky

- [`META-INF/`](META-INF/AGENTS.md) — Metadáta (`META-INF`) na classpath.

## Súbory

- `springns-tags-1.4.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test`.
