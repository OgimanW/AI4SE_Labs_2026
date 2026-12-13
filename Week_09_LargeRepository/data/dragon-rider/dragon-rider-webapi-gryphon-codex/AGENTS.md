# AGENTS.md — `dragon-rider-webapi-gryphon-codex`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-webapi-gryphon-codex**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Jersey 2 aplikácia nad `dragon-rider-webapi`: registrácia resources, filtre autentifikácie/autorizácie (API kľúč, Basic), event listenery a HTTP klienti `RelicVaultHttp`/`PropertyStoreHttp` (store, ktorý volá vzdialené REST API).

## Závislosti (z `pom.xml`)

- `dragon-rider-webapi`, `javax.ws.rs-api`, `dragon-rider-utils-json`, `jackson-core`, `jackson-annotations`, `jackson-databind`, `jackson-dataformat-xml`, `jackson-dataformat-yaml`, `jackson-datatype-joda`, `jackson-jaxrs-base`, `jackson-jaxrs-json-provider`, `jsr250-api`, `jersey-client`, `jersey-common`, `jersey-server`, `jersey-media-json-jackson`, `jersey-container-servlet`, `jersey-grizzly-connector`, `jersey-test-framework-core`, `jersey-test-framework-provider-grizzly2`, `grizzly-http-servlet`, `javax.servlet-api`, `swagger-jersey2-jaxrs`
- test: `dragon-rider-test`, `spring-test`, `junit`, `mockito-all`, `jcl-over-slf4j`, `logback-classic`

Modul obsahuje 39 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-webapi-gryphon-codex` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Testy bežia na Grizzly test frameworku (`jersey-test-framework`).

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-webapi-gryphon-codex -am test`.
