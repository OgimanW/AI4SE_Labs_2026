# AGENTS.md — `dragon-rider-herald-hall`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-herald-hall**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Príkazový riadok (CLI/shell) nad DragonRider – ovládanie features cez SSH/terminál (`MainHeraldHall`, `DragonRiderHeraldHallProcessor`), ANSI farby v `ansi`.

## Závislosti (z `pom.xml`)

- `jansi`, `jcl-over-slf4j`, `logback-classic`, `dragon-rider-rune-ward`, `dragon-rider-store-rune-coffer`, `commons-cli`, `commons-lang`
- test: `junit`

Modul obsahuje 16 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-herald-hall` (štandardný Maven layout).

## Súbory

- `README.md` — Dokumentácia modulu – Command line interface (HERALDHALL) for DRAGONRIDER
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Výstup do konzoly ide cez `AnsiTerminal`; OS-špecifické veci v `util/OSUtil`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-herald-hall -am test`.
