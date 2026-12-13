# AGENTS.md — `dragon-rider-test/src/main/java/org/dragonrider/test/security`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-test](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [test](../AGENTS.md) › **security**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.test.security` (main) – bezpečnosť a autorizácia.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DefaultAuthorisationManager.java` | trieda | implements `AuthorizationsManager` | Helper to test `DefaultAuthorisationManager` interface. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-test -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
