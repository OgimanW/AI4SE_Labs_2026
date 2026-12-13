# AGENTS.md — `dragon-rider-web/src/main/java/org/dragonrider/web/taglib`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **taglib**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.taglib` (main): Collection of tags to check feature

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractFeatureTag.java` | abstraktná trieda | extends `TagSupport` | Parent class for DRAGONRIDER TagLib library. |
| `FeatureTagDisable.java` | trieda | extends `AbstractFeatureTag` | Content of enclosing tag will be displayed if feature not enable. |
| `FeatureTagEnable.java` | trieda | extends `AbstractFeatureTag` | Taglib to filter display based on `Feature` status within `RelicVault`. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
