# AGENTS.md — `dragon-rider-web/src/main/resources/META-INF/tags`

Cesta: [dragon-rider](../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../AGENTS.md) › [src](../../../../AGENTS.md) › [main](../../../AGENTS.md) › [resources](../../AGENTS.md) › [META-INF](../AGENTS.md) › **tags**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

TLD deskriptor JSP tagov `<dragon-rider:enable>` / `<dragon-rider:disable>` (triedy v `org.dragonrider.web.taglib`).

## Súbory

- `dragon-rider.tld` — Deskriptor JSP tag library.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
