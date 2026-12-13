# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [java](../../AGENTS.md) › [org](../AGENTS.md) › **dragonrider**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider` (main): Main classes to use and administrate Features and Properties.

## Podpriečinky

- [`audit/`](audit/AGENTS.md) — Balíček `org.dragonrider.audit` (main): Provides Audit and monitoring related to feature toggle
- [`cache/`](cache/AGENTS.md) — Balíček `org.dragonrider.cache` (main): Provides a cache proxy in ordre to limit overhead when reading Feature or Pro^perties in external storages.
- [`conf/`](conf/AGENTS.md) — Balíček `org.dragonrider.conf` (main): Provides parsers to initialize the framework with xml definition files.
- [`core/`](core/AGENTS.md) — Balíček `org.dragonrider.core` (main): Provides core classes and beans (as Feature, RelicVault) to implement feature toggle.
- [`exception/`](exception/AGENTS.md) — Balíček `org.dragonrider.exception` (main): Provides custom unchecked (Runtime) exceptions raised by the framework (e.g FeatureNotFoundException).
- [`mapper/`](mapper/AGENTS.md) — Balíček `org.dragonrider.mapper` (main): Provides interfaces and abstraction to implement mapping from beans to storage technology.
- [`property/`](property/AGENTS.md) — Balíček `org.dragonrider.property` (main): Provides beans to work with dragonrider types Property .
- [`security/`](security/AGENTS.md) — Balíček `org.dragonrider.security` (main): Provides definitions for security (permissions) in Feature Toggle
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.store` (main): Provides default stores to persist features (InMemory and JDBC).
- [`strategy/`](strategy/AGENTS.md) — Balíček `org.dragonrider.strategy` (main): Provides ad-hoc flipping strategies for business and infrastructure Toggles.
- [`utils/`](utils/AGENTS.md) — Balíček `org.dragonrider.utils` (main): Provides utilities static classes (File, IO, Time...)
- [`web/`](web/AGENTS.md) — Balíček `org.dragonrider.web` (main): Provides bean definitions to work with web (API).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `DragonRider.java` | trieda | — | Principal class stands as public api to work with DRAGONRIDER. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
