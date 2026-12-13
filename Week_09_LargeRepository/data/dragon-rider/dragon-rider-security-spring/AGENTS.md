# AGENTS.md — `dragon-rider-security-spring`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-security-spring**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

`SpringSecurityAuthorisationManager` – `AuthorizationsManager` napojený na Spring Security.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `spring-context`, `spring-security-core`, `spring-security-web`, `spring-security-config`
- test: `junit`, `jcl-over-slf4j`, `logback-classic`, `spring-test`

Modul obsahuje 3 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-security-spring` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Malý modul; testy sú v `org.dragonrider.security.test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-security-spring -am test`.
