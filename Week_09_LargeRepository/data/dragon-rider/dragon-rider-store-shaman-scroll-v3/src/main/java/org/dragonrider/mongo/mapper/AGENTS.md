# AGENTS.md — `dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/mapper`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-shaman-scroll-v3](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [mongo](../AGENTS.md) › **mapper**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.mongo.mapper` (main): Describe feature within shamanscroll.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `FeatureDocumentBuilder.java` | trieda | — | Mongo object builder. |
| `MongoEventMapper.java` | trieda | implements `EventMapper` | Implementation of mapper for events. |
| `MongoFeatureMapper.java` | trieda | implements `FeatureMapper` | — |
| `MongoPropertyMapper.java` | trieda | implements `PropertyMapper` | Implementation of `PropertyMapper` to work with ShamanScroll. |
| `PropertyDocumentBuilder.java` | trieda | — | Mongo object builder. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-shaman-scroll-v3 -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
