# AGENTS.md — `dragon-rider-rune-ward/src/main/java/org/dragonrider/spring`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **spring**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.spring` (main) – obsahuje len podbalíčky.

## Podpriečinky

- [`autowire/`](autowire/AGENTS.md) — Balíček `org.dragonrider.spring.autowire` (main): Provide Injection of control and autowiring through dedicated annotation.
- [`namespace/`](namespace/AGENTS.md) — Balíček `org.dragonrider.spring.namespace` (main): Provide simplified Capabilities to create DRAGONRIDER context.
- [`placeholder/`](placeholder/AGENTS.md) — Balíček `org.dragonrider.spring.placeholder` (main): Substitutions in Spring XML Definition files with @dragonriderProperty

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
