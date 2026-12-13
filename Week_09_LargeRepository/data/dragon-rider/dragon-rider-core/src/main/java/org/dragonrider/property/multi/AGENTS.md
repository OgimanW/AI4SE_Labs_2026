# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/property/multi`

Cesta: [dragon-rider](../../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../../AGENTS.md) › [src](../../../../../../AGENTS.md) › [main](../../../../../AGENTS.md) › [java](../../../../AGENTS.md) › [org](../../../AGENTS.md) › [dragonrider](../../AGENTS.md) › [property](../AGENTS.md) › **multi**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.property.multi` (main): Provides beans to work with dragonrider multivalued types :Property >.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractPropertyList.java` | abstraktná trieda | extends `AbstractPropertyMultiValued`; implements `List` | SuperClass for property as lists. |
| `AbstractPropertyMap.java` | abstraktná trieda | extends `Property`; implements `Map` | — |
| `AbstractPropertyMultiValued.java` | abstraktná trieda | extends `Property`; implements `Collection` | Super class to work with multivalued properties. |
| `AbstractPropertySet.java` | abstraktná trieda | extends `AbstractPropertyMultiValued`; implements `Set` | SuperClass for property as lists. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
