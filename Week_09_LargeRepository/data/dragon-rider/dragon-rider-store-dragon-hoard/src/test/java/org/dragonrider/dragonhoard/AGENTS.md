# AGENTS.md — `dragon-rider-store-dragon-hoard/src/test/java/org/dragonrider/dragonhoard`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-store-dragon-hoard](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **dragonhoard**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.dragonhoard` (test) – obsahuje len podbalíčky.

## Podpriečinky

- [`store/`](store/AGENTS.md) — Testy v balíčku `org.dragonrider.dragonhoard.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-dragon-hoard -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
