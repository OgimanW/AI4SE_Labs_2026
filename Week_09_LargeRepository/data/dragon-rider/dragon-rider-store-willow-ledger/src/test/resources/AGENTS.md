# AGENTS.md — `dragon-rider-store-willow-ledger/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-willow-ledger](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-store-willow-ledger` (konfigurácie, testovacie dáta).

## Súbory

- `applicationContext-jdbc-test.xml` — Spring XML aplikačný kontext.
- `ddl-prefix-data.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `ddl-prefix-schema.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `ff-store.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `schemanamed-ff-store.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-willow-ledger -am test`.
