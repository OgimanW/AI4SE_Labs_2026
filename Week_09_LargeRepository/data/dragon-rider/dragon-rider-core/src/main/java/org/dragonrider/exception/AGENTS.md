# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/exception`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **exception**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.exception` (main): Provides custom unchecked (Runtime) exceptions raised by the framework (e.g FeatureNotFoundException).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AuditAccessException.java` | trieda | extends `RuntimeException` | Error when accessing AUDIT Tables. |
| `FeatureAccessException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Feature not found. |
| `FeatureAlreadyExistException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Feature not found. |
| `FeatureNotFoundException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Feature not found. |
| `GroupNotFoundException.java` | trieda | extends `RuntimeException` | Group operations are available only if group exist, toherwise this exception is raised. |
| `InvalidPropertyTypeException.java` | trieda | extends `RuntimeException` | — |
| `PropertyAccessException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Feature not found. |
| `PropertyAlreadyExistException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Feature not found. |
| `PropertyNotFoundException.java` | trieda | extends `RuntimeException` | Store could be parameterized to through exception when Property not found. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
