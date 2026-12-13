# AGENTS.md — `dragon-rider-store-phoenix-nest/src/test/java/org/dragonrider/store`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-phoenix-nest](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **store**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.store` (test) – obsahuje len podbalíčky.

## Podpriečinky

- [`it/`](it/AGENTS.md) — Testy v balíčku `org.dragonrider.store.it` – integračné testy (typicky vyžadujú bežiaci externý systém).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-phoenix-nest -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
