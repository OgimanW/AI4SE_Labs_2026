# AGENTS.md — `dragon-rider-rune-ward`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-rune-ward**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Spring integrácia: AOP anotácia `@Flip` (`FeatureAdvisor`, `FeatureAutoProxy`), autowiring `@DRAGONRIDERFeature`/`@DRAGONRIDERProperty`, vlastný Spring XML namespace (`springns-tags-1.4.xsd`, `META-INF/spring.handlers|schemas`) a placeholder `${...}` pre properties.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `slf4j-api`, `spring-context`
- test: `spring-test`, `dragon-rider-test`, `spring-aspects`

Modul obsahuje 55 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-rune-ward` (štandardný Maven layout).

## Súbory

- `.gitignore` — Git ignore pravidlá.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Zmena XML tagov vyžaduje súčasnú úpravu XSD, `DragonRiderNameSpaceHandler` aj `META-INF/spring.schemas`. Testovacie balíčky `runeward/test/*` sú vzorové beany pre AOP scenáre.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-rune-ward -am test`.
