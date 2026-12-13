# AGENTS.md — `dragon-rider-test/src/main/java/org/dragonrider/test`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-test](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.test` (main): Provide utilities for tests.

## Podpriečinky

- [`audit/`](audit/AGENTS.md) — Balíček `org.dragonrider.test.audit` (main).
- [`cache/`](cache/AGENTS.md) — Balíček `org.dragonrider.test.cache` (main): SuperClasses to test CacheManager with AdHoc tests
- [`propertystore/`](propertystore/AGENTS.md) — Balíček `org.dragonrider.test.propertystore` (main): SuperClasses to test property stores.
- [`security/`](security/AGENTS.md) — Balíček `org.dragonrider.test.security` (main) – bezpečnosť a autorizácia.
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.test.store` (main): SuperClasses to test features stores.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AssertDragonRider.java` | trieda | — | Give utilities method for tests. |
| `TestsDragonRiderConstants.java` | trieda | — | For coherence, each store implementation will be tested with same dataset. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-test -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
