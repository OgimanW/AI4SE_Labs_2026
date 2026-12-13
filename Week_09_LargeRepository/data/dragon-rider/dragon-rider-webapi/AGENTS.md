# AGENTS.md — `dragon-rider-webapi`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-webapi**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

REST API (JAX-RS 1 / JSR-311) nad DragonRider: resources v `web/api/resources`, DTO `*ApiBean` v `resources/domain`, Swagger konfigurácia, bezpečnostný kontext.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `jsr311-api`, `swagger-annotations`, `swagger-jaxrs`, `jackson-annotations`, `jsr250-api`, `dragon-rider-utils-json`
- test: `junit`

Modul obsahuje 29 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-webapi` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Zmena `*ApiBean` mení JSON kontrakt API a dotýka sa aj klientov v `dragon-rider-webapi-gryphon-codex` (`RelicVaultHttp`, `PropertyStoreHttp`).

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi -am test`.
