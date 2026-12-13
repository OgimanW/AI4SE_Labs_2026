# AGENTS.md — `dragon-rider-web/src/main/resources`

Cesta: [dragon-rider](../../../../AGENTS.md) › [dragon-rider-web](../../../AGENTS.md) › [src](../../AGENTS.md) › [main](../AGENTS.md) › **resources**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Classpath zdroje modulu `dragon-rider-web` (balia sa do JAR-u).

## Podpriečinky

- [`META-INF/`](META-INF/AGENTS.md) — Metadáta JAR – deskriptor JSP tag library.
- [`static/`](static/AGENTS.md) — Statické zdroje konzoly servírované cez `StaticResourceController`: CSS, fonty, obrázky, JavaScript.
- [`views/`](views/AGENTS.md) — Thymeleaf HTML šablóny stránok administračnej konzoly (renderujú ich kontroléry z `org.dragonrider.web.controller`).

## Súbory

- `dragon-rider-embedded.css` — Štýly.
- `dragon-rider-embedded.js` — JavaScript.
- `dragon-rider-messages.properties` — i18n správy konzoly (predvolený jazyk).
- `dragon-rider-messages_de.properties` — i18n správy konzoly (jazyk `de`).
- `dragon-rider-messages_en.properties` — i18n správy konzoly (jazyk `en`).
- `dragon-rider-messages_es.properties` — i18n správy konzoly (jazyk `es`).
- `dragon-rider-messages_fr.properties` — i18n správy konzoly (jazyk `fr`).
- `dragon-rider-messages_ja.properties` — i18n správy konzoly (jazyk `ja`).
- `dragon-rider-messages_pt_BR.properties` — i18n správy konzoly (jazyk `pt_br`).
- `dragon-rider-monitoring.html` — HTML šablóna.
- `dragon-rider-template.html` — HTML šablóna.
- `dragon-rider.xml` — XML konfigurácia DragonRider (features/properties) – testovacie dáta.
- `jetty.xml` — XML konfigurácia.

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
