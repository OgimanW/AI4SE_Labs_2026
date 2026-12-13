# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/strategy`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **strategy**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.strategy` (main): Provides ad-hoc flipping strategies for business and infrastructure Toggles.

## Podpriečinky

- [`el/`](el/AGENTS.md) — Balíček `org.dragonrider.strategy.el` (main): Provides a flipping strategy with a expression language analyzer (Boole Algebra).
- [`time/`](time/AGENTS.md) — Balíček `org.dragonrider.strategy.time` (main): Provides flipping strategies time-oriented (ReleaseDate, OfficeHours..)

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `BlackListStrategy.java` | trieda | extends `ClientFilterStrategy` | BLOCK acces for defined list of Clients. |
| `ClientFilterStrategy.java` | trieda | extends `RevolvingDoctrine` | This strategy will check hostName and flipped only if it's contained in expected list. |
| `DarkLaunchStrategy.java` | trieda | extends `PonderationStrategy` | The Dark Launch devops pattern is the capacity for a system to enable a new feature for a subset of incoming requests and measure if the new feature introduce some overhead. |
| `PonderationStrategy.java` | trieda | extends `RevolvingDoctrine`; implements `Serializable` | This strategy will flip feature as soon as the release date is reached. |
| `RevolvingDoctrine.java` | abstraktná trieda | implements `ToggleDoctrine` | Super class for `ToggleDoctrine` implementation with utilities. |
| `ServerFilterStrategy.java` | trieda | extends `RevolvingDoctrine` | This strategy will check hostName and flipped only if it's contained in expected list. |
| `WhiteListStrategy.java` | trieda | extends `ClientFilterStrategy` | OPEN ACCES to listed client hostname. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
