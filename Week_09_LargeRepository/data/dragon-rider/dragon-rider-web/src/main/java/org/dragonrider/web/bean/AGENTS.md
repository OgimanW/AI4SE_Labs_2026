# AGENTS.md — `dragon-rider-web/src/main/java/org/dragonrider/web/bean`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [web](../AGENTS.md) › **bean**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.web.bean` (main).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `HomeBean.java` | trieda | implements `Serializable` | Webbean to display home information |
| `Interval.java` | trieda | — | Interval to look |
| `WebConstants.java` | trieda | — | All constants |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
