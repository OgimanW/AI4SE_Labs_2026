# AGENTS.md — `dragon-rider-utils-json/src/main/java/org/dragonrider/utils/json`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-utils-json](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [utils](../AGENTS.md) › **json**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.utils.json` (main): Parser to help parsing features into JSON.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRiderCustomObjectMapper.java` | trieda | — | — |
| `EventJsonParser.java` | trieda | — | Unmarshalling event data from JSON using Jackson. |
| `FeatureJsonParser.java` | trieda | — | Unmarshalling data from JSON with Jackson. |
| `PropertyJsonParser.java` | trieda | — | Unmarshalling data from JSON with Jackson. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-utils-json -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
