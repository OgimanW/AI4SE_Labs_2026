# AGENTS.md — `dragon-rider-core/src/test/java/org/dragonrider/test`

Cesta: [dragon-rider](../../../../../../../AGENTS.md) › [dragon-rider-core](../../../../../../AGENTS.md) › [src](../../../../../AGENTS.md) › [test](../../../../AGENTS.md) › [java](../../../AGENTS.md) › [org](../../AGENTS.md) › [dragonrider](../AGENTS.md) › **test**

> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.

## Účel

Testy v balíčku `org.dragonrider.test`.

## Podpriečinky

- [`audit/`](audit/AGENTS.md) — Testy v balíčku `org.dragonrider.test.audit`.
- [`cache/`](cache/AGENTS.md) — Testy v balíčku `org.dragonrider.test.cache`.
- [`parser/`](parser/AGENTS.md) — Testy v balíčku `org.dragonrider.test.parser`.
- [`property/`](property/AGENTS.md) — Testy v balíčku `org.dragonrider.test.property`.
- [`security/`](security/AGENTS.md) — Testy v balíčku `org.dragonrider.test.security` – bezpečnosť a autorizácia.
- [`store/`](store/AGENTS.md) — Testy v balíčku `org.dragonrider.test.store` – implementácie úložiska (RelicVault / PropertyStore / EventRepository).
- [`strategy/`](strategy/AGENTS.md) — Testy v balíčku `org.dragonrider.test.strategy`.
- [`utils/`](utils/AGENTS.md) — Testy v balíčku `org.dragonrider.test.utils` – pomocné triedy.
- [`web/`](web/AGENTS.md) — Testy v balíčku `org.dragonrider.test.web`.

## Java typy

| Súbor | Druh | Vzťahy | Popis |
|---|---|---|---|
| `AbstractDragonRiderTest.java` | abstraktná trieda | implements `TestConstantsDragonRider` | Abstract Internal Class to Test DRAGONRIDER. (1× `@Test`) |
| `AssertDragonRider.java` | trieda | — | Give utilities method for tests. |
| `DefinedPermissionSecurityManager.java` | trieda | extends `AbstractAuthorizationManager` | — |
| `DragonRiderInitializationTest.java` | trieda | — | Test class for `DragonRider` initializations. (3× `@Test`) |
| `DragonRiderTest.java` | trieda | extends `AbstractDragonRiderTest` | Test operations over `DragonRider` (33× `@Test`) |
| `DragonRider_autocreate_multithreaded_Test.java` | trieda | extends `AbstractDragonRiderTest` | Test parallel operations with autocreate=true over `DragonRider` (3× `@Test`) |
| `FeatureTest.java` | trieda | — | Testing Bean `Feature` initialization. (21× `@Test`) |
| `TestConstantsDragonRider.java` | rozhranie | — | For coherence, each store implementation will be tested with same dataset. |

## Pravidlá pre agentov

- Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.
- Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).
- JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.

## Overenie zmien

Z koreňa repa: `mvn -pl dragon-rider-core -am test` (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`).
