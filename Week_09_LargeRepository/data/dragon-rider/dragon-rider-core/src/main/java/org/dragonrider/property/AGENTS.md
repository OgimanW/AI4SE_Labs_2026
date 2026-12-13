# AGENTS.md — `dragon-rider-core/src/main/java/org/dragonrider/property`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [main](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **property**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Balíček `org.dragonrider.property` (main): Provides beans to work with dragonrider types Property .

## Podpriečinky

- [`multi/`](multi/AGENTS.md) — Balíček `org.dragonrider.property.multi` (main): Provides beans to work with dragonrider multivalued types :Property >.
- [`store/`](store/AGENTS.md) — Balíček `org.dragonrider.property.store` (main): Provides default stores to persist Properties (InMemory and JDBC).
- [`util/`](util/AGENTS.md) — Balíček `org.dragonrider.property.util` (main): Provides utilities classes for Properties (Factory, Json).

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `BasePropertyBean.java` | trieda | — | Created by georgekankava on 6/7/16. |
| `EstateScroll.java` | trieda | extends `Property` | Default implementation of `Property` as Simple string property. |
| `Property.java` | abstraktná trieda | implements `Serializable` | Abstraction of Property. |
| `PropertyBigDecimal.java` | trieda | extends `Property` | Implementation of a property of type INT. |
| `PropertyBigInteger.java` | trieda | extends `Property` | Implementation of a property of type INT. |
| `PropertyBoolean.java` | trieda | extends `Property` | Boolean Property. |
| `PropertyByte.java` | trieda | extends `Property` | Boolean Property. |
| `PropertyCalendar.java` | trieda | extends `Property` | — |
| `PropertyClass.java` | trieda | extends `Property` | Implementation of Property for java `Class`. |
| `PropertyDate.java` | trieda | extends `Property` | — |
| `PropertyDouble.java` | trieda | extends `Property` | Représentation of a property double |
| `PropertyFloat.java` | trieda | extends `Property` | Représentation of a property double |
| `PropertyInstant.java` | trieda | extends `Property` | Creatoin of property. |
| `PropertyInt.java` | trieda | extends `Property` | Implementation of a property of type INT. |
| `PropertyLocalDateTime.java` | trieda | extends `Property` | Creatoin of property. |
| `PropertyLogLevel.java` | trieda | extends `Property` | Custom property to code a logLevel. |
| `PropertyLong.java` | trieda | extends `Property` | Implementation of a property of type INT. |
| `PropertyShort.java` | trieda | extends `Property` | Implementation of a property of type INT. |

## Súbory

- `package-info.java` — Javadoc balíčka (popis účelu balíčka).

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
