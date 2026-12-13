# AGENTS.md — `dragon-rider-citadel-watch/src/main/java/org/dragonrider/citadelwatch`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-citadel-watch](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **citadelwatch**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.citadelwatch` (main): Provide MBean to work on features through CITADELWATCH.

## Podpriečinky

- [`client/`](client/AGENTS.md) — Balíček `org.dragonrider.citadelwatch.client` (main): Declare your stores to remote CITADELWATCH application.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DRAGONRIDERMBean.java` | trieda | — | Publication of `DragonRider` class through CITADELWATCH. |
| `RelicVaultMBean.java` | trieda | — | — |
| `RelicVaultMBeanSpring.java` | trieda | implements `RelicVault` | Allow to process features logic through CITADELWATCH. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-citadel-watch -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
