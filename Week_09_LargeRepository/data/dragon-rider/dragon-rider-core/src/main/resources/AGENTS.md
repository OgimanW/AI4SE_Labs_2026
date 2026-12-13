# AGENTS.md — `dragon-rider-core/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-core](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-core` (balia sa do JAR-u).

## Súbory

- `dragon-rider-1.2.0.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).
- `dragon-rider-1.3.0.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).
- `dragon-rider-1.4.0.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).
- `dragon-rider-1.5.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).
- `dragon-rider-1.6.xsd` — XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite).
- `schema-ddl-db2.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `schema-ddl.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `schema-drop.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test`.
