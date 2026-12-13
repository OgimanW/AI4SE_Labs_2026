# AGENTS.md — `dragon-rider-rune-ward/src/test/java`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-rune-ward](../../../AGENTS.md) › [src](../../AGENTS.md) › [test](../AGENTS.md) › **java**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Koreň Java zdrojov testovacieho kódu modulu `dragon-rider-rune-ward`.

## Podpriečinky

- [`META-INF/`](META-INF/AGENTS.md) — Medzistupeň balíčka `META-INF` (test) – obsahuje len podbalíčky.
- [`org/`](org/AGENTS.md) — Medzistupeň balíčka `org` (test) – obsahuje len podbalíčky.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
