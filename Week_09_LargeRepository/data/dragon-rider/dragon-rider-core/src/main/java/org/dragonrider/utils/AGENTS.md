# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/utils`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **utils**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.utils` (main): Provides utilities static classes (File, IO, Time...)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `GeneratorUtils.java` | trieda | — | Generation of Java Interface. |
| `IOUtil.java` | trieda | — | Utilities to work with IO and Networking. |
| `JdbcUtils.java` | trieda | — | Group utilities methods to work with low-level JDBC. |
| `JsonUtils.java` | trieda | — | Custom implementation of serialization : faster + no jackson dependency |
| `MappingUtil.java` | trieda | — | Utility class to work with parameters. |
| `OptionalEx.java` | trieda | — | — |
| `TimeUtils.java` | trieda | — | Utilities methods about, time & dates |
| `Util.java` | trieda | — | Tips and tricks to be less verbose. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
