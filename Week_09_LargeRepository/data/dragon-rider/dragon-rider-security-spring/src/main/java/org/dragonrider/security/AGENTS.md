# AGENTS.md — `dragon-rider-security-spring/src/main/java/org/dragonrider/security`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-security-spring](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **security**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.security` (main): Implementation of AuthorisationManager using SpringSecutiry.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `SpringSecurityAuthorisationManager.java` | trieda | extends `AbstractAuthorizationManager` | Implementation of `AuthorizationsManager` with SpringSecurity framework. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-security-spring -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
