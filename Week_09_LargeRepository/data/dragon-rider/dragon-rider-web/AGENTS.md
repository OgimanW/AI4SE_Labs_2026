# AGENTS.md — `dragon-rider-web`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-web**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Embedded webová administračná konzola (Thymeleaf + servlety): `HeraldServlet`, `DragonRiderDispatcherServlet`, kontroléry v `controller`, JSP taglib a Thymeleaf dialekt, statické zdroje (Bootstrap, jQuery, jqPlot) a i18n správy.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `commons-io`, `commons-fileupload`, `servlet-api`, `jsp-api`, `jstl`, `activation`, `jaxb-api`, `taglibs-standard-impl`, `thymeleaf`, `jcl-over-slf4j`
- test: `junit`, `mockito-core`, `spring-test`, `javax.servlet-api`

Modul obsahuje 34 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-web` (štandardný Maven layout).

## Súbory

- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- Šablóny sú vo `src/main/resources/views`, preklady v `dragon-rider-messages_*.properties` – nový kľúč pridaj do všetkých jazykových súborov. Knižnice tretích strán v `static/js` neupravuj.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
