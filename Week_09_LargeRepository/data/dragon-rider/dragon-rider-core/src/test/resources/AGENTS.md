# AGENTS.md — `dragon-rider-core/src/test/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-core](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testovacie classpath zdroje modulu `dragon-rider-core` (konfigurácie, testovacie dáta).

## Súbory

- `applicationContext.xml` — Spring XML aplikačný kontext.
- `ddl-prefix-data.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `ddl-prefix-schema.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `dragon-rider-parser-all.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-rider-parser-features.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-rider-parser-properties.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `dragon-rider.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `ff-invalidstore.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `ff-store.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `logback.xml` — Konfigurácia logovania (Logback).
- `named-schema-ddl.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `schemanamed-ff-store.sql` — SQL skript (schéma/dáta pre JDBC úložisko alebo testy).
- `test-clientFilterStrategy.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-expressionFlipStategy-ok.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko1.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko2.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko3.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko4.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko5.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko6.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-feature-ko7.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-featureXmlParserTest-import-export.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-featureXmlParserTest-ko-enablerequired.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-featureXmlParserTest-ko-uidrequired.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-featureXmlParserTest-ok.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-ponderationStrategy-ko.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-ponderationStrategy-ok.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-property1.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-property2.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-property3.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-property4.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-property5.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-releaseDateStrategyTest-ok.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-serverFilterStrategy.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `test-strategy-officehour.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test`.
