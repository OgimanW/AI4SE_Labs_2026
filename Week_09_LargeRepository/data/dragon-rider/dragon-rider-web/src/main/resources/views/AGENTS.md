# AGENTS.md — `dragon-rider-web/src/main/resources/views`

Cesta: [dragon-rider](../../../../../AGENTS.md) › [dragon-rider-web](../../../../AGENTS.md) › [src](../../../AGENTS.md) › [main](../../AGENTS.md) › [resources](../AGENTS.md) › **views**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Thymeleaf HTML šablóny stránok administračnej konzoly (renderujú ich kontroléry z `org.dragonrider.web.controller`).

## Súbory

- `view-404.html` — Thymeleaf šablóna stránky konzoly.
- `view-audit.html` — Thymeleaf šablóna stránky konzoly.
- `view-featureUsage.html` — Thymeleaf šablóna stránky konzoly.
- `view-features.html` — Thymeleaf šablóna stránky konzoly.
- `view-header.html` — Thymeleaf šablóna stránky konzoly.
- `view-home.html` — Thymeleaf šablóna stránky konzoly.
- `view-infos.html` — Thymeleaf šablóna stránky konzoly.
- `view-messages.html` — Thymeleaf šablóna stránky konzoly.
- `view-modal-features.html` — Thymeleaf šablóna stránky konzoly.
- `view-modal-home.html` — Thymeleaf šablóna stránky konzoly.
- `view-modal-properties.html` — Thymeleaf šablóna stránky konzoly.
- `view-navbar.html` — Thymeleaf šablóna stránky konzoly.
- `view-properties.html` — Thymeleaf šablóna stránky konzoly.
- `view-settings.html` — Thymeleaf šablóna stránky konzoly.
- `view-timeSeries.html` — Thymeleaf šablóna stránky konzoly.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.
- Thymeleaf atribúty (`th:*`) a i18n kľúče (`#{...}`) musia existovať v `dragon-rider-messages*.properties`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
