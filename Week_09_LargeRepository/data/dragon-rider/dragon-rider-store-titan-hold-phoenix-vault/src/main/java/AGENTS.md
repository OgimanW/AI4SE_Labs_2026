# AGENTS.md — `dragon-rider-store-titan-hold-phoenix-vault/src/main/java`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-store-titan-hold-phoenix-vault](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **java**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Koreň Java zdrojov produkčného kódu modulu `dragon-rider-store-titan-hold-phoenix-vault`.

## Podpriečinky

- [`org/`](org/AGENTS.md) — Medzistupeň balíčka `org` (main) – obsahuje len podbalíčky.

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-store-titan-hold-phoenix-vault -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
