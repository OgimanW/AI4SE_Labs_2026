# AGENTS.md — `dragon-rider-web/src/main/resources/static/img/db`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-web](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [resources](../../../AGENTS.md) › [static](../../AGENTS.md) › [img](../AGENTS.md) › **db**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Ikony typov úložísk zobrazované na stránke s informáciami o store.

## Binárne zdroje

26 súborov (obrázky/fonty): `db-council-seal.png`, `db-dragon-hoard.png`, `db-ember-forge.png`, `db-ember-ledger.png`, `db-eureka.png`, `db-goblin-vault.png`, `db-guild-charter.png`, `db-inmemory.png`, `db-jdbc.png`, `db-jhipster.png`, `db-knot-weaver.png`, `db-maria.png`, `db-mongo.png`, `db-oracle.png`, `db-phoenix-nest.png`, `db-phoenix-vault.png`, `db-postgres.png`, `db-raven-roost.png`, `db-sorceress-chronicle.png`, `db-sqlserver.png`, `db-storm-forge.png`, `db-terracotta.png`, `db-titan-hold-griffin-seal.png`, `db-titan-vault.png`, `db-willow-ledger.png`, `db-wyvern-spring.png`

## Pravidlá pre agentov

- Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r "<názov súboru>"`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-web -am test`.
