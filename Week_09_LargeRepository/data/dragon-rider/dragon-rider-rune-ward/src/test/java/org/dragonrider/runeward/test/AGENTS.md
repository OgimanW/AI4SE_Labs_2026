# AGENTS.md — `dragon-rider-rune-ward/src/test/java/org/dragonrider/runeward/test`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [test](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [runeward](../AGENTS.md) › **test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Medzistupeň balíčka `org.dragonrider.runeward.test` (test) – obsahuje len podbalíčky.

## Podpriečinky

- [`context/`](context/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.context`.
- [`exception/`](exception/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.exception` – výnimky.
- [`goodbye/`](goodbye/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.goodbye`.
- [`greeting/`](greeting/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.greeting`.
- [`limit/`](limit/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.limit`.
- [`noalterbean/`](noalterbean/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.noalterbean`.
- [`noannotation/`](noannotation/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.noannotation`.
- [`service/`](service/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.service`.
- [`wholeclass/`](wholeclass/AGENTS.md) — Testy v balíčku `org.dragonrider.runeward.test.wholeclass`.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
