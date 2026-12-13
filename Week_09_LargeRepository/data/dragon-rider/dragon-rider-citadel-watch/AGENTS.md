# AGENTS.md — `dragon-rider-citadel-watch`

Cesta: [dragon-rider](../AGENTS.md) › **dragon-rider-citadel-watch**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

JMX: MBeany nad DragonRider (`DRAGONRIDERMBean`, `RelicVaultMBean`, Spring verzia) a klienti na vzdialený prístup k úložiskám cez JMX.

## Závislosti (z `pom.xml`)

- `dragon-rider-core`, `spring-context`
- test: `junit`, `dragon-rider-test`, `jcl-over-slf4j`, `logback-classic`, `spring-test`

Modul obsahuje 11 Java súborov.

## Podpriečinky

- [`src/`](src/AGENTS.md) — Zdrojový strom modulu `dragon-rider-citadel-watch` (štandardný Maven layout).

## Súbory

- `README.md` — Dokumentácia modulu – What is DRAGONRIDER-citadel-watch ?
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Pravidlá pre agentov

- ObjectName `org.dragon-rider.citadel-watch:type=DRAGONRIDER` je verejný kontrakt – nemeň ho.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-citadel-watch -am test`.
