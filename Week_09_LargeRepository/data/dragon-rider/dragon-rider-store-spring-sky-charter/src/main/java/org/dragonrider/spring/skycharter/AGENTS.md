# AGENTS.md — `dragon-rider-store-spring-sky-charter/src/main/java/org/dragonrider/spring/skycharter`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-store-spring-sky-charter](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [spring](../AGENTS.md) › **skycharter**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.spring.skycharter` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`source/`](source/AGENTS.md) — Balíček `org.dragonrider.spring.skycharter.source` (main): Use DragonRider as data source for Spring Cloud Config
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.spring.skycharter.store` (main) – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-spring-sky-charter -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
