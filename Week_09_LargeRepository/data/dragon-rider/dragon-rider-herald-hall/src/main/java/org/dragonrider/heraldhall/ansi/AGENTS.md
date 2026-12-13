# AGENTS.md — `dragon-rider-herald-hall/src/main/java/org/dragonrider/heraldhall/ansi`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-herald-hall](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [heraldhall](../AGENTS.md) › **ansi**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.heraldhall.ansi` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AnsiBackGroundColor.java` | enum | — | Foreground color in ANSI Terminal |
| `AnsiConstants.java` | rozhranie | — | Ansi Escape chars. |
| `AnsiForegroundColor.java` | enum | — | Foreground color in ANSI Terminal |
| `AnsiTerminal.java` | trieda | implements `AnsiConstants` | Work with terminal. |
| `AnsiTextAttribute.java` | enum | — | Foreground color in ANSI Terminal |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-herald-hall -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
