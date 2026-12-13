# AGENTS.md — `dragon-rider`

## Účel

Koreň multi-module Maven projektu **DragonRider** (verzia 1.8.3, Java 8) – knižnica pre *feature toggles / feature flipping*: zapínanie a vypínanie funkcionalít za behu, obmedzenie na skupiny používateľov a vlastné stratégie prepínania.

## Architektúra

- `dragon-rider-core` – jadro (fasáda, model, rozhrania úložísk, stratégie, audit, cache). Všetko ostatné závisí od neho.
- `dragon-rider-test` – zdieľané kontraktové testy pre úložiská (používa sa ako test závislosť).
- `dragon-rider-store-*` – implementácie úložísk pre konkrétne technológie (tabuľka nižšie).
- Integrácie: `rune-ward` (Spring AOP/namespace), `security-spring`, `citadel-watch` (JMX), `herald-hall` (CLI), `strategy-oracle-brew` (Drools).
- Web: `dragon-rider-web` (admin konzola), `dragon-rider-webapi` (REST, JAX-RS 1), `dragon-rider-webapi-gryphon-codex` (Jersey 2 + HTTP klient), `dragon-rider-utils-json` (JSON).

## Slovník (doménové názvy v kóde)

| Názov v kóde | Význam |
|---|---|
| `DragonRider` | Hlavná fasáda knižnice (`org.dragonrider.DragonRider`): `check(featureId)`, `enable/disable`, `createFeature`, properties, audit, cache. |
| `Feature` | Prepínač (feature toggle): id, enable, description, group, permissions, flipping strategy, custom properties. |
| `RelicVault` | Rozhranie úložiska features (feature store). `AbstractRelicVault`, `InMemoryRelicVault`, `KeyValueRelicVault`. |
| `RelicLedger` | JDBC implementácia `RelicVault` v core. |
| `PropertyStore` / `EstateLedger` | Úložisko properties / jeho JDBC implementácia v core. |
| `EstateScroll` | Predvolená textová property (`extends Property<String>`) v `org.dragonrider.property`. |
| `EventRepository` / `SettlementLedger` | Úložisko audit udalostí / jeho JDBC implementácia v core. |
| `ToggleDoctrine` | Rozhranie flipping stratégie (rozhoduje, či je zapnutá feature naozaj aktívna). |
| `ToggleContext` | Kontext vykonania (kľúč–hodnota) odovzdávaný stratégii. |
| `RevolvingDoctrine` | Bázová abstraktná stratégia v `org.dragonrider.strategy`. |
| `RuneProvider` | Rozhranie, ktoré webová konzola volá na získanie inštancie `DragonRider`. |
| `HeraldServlet` | Servlet embedded webovej konzoly (`dragon-rider-web`). |
| `AuthorizationsManager` | Abstrakcia nad zdrojom rolí používateľa (napr. Spring Security). |
| `DRAGONRIDERCacheManager` | Rozhranie cache vrstvy pred úložiskami (`DragonRiderCacheProxy`). |

## Moduly a technológie

Fantasy názvy modulov zakrývajú použitú technológiu; mapovanie je odvodené zo závislostí:

| Modul | Technológia (podľa závislostí v `pom.xml`) |
|---|---|
| `dragon-rider-store-council-seal` | Consul (`consul-client`) |
| `dragon-rider-store-dragon-hoard` | CouchDB (`ektorp`, `lightcouch`) |
| `dragon-rider-store-ember-forge` | Apache Ignite (cez JCache z `rune-coffer`) |
| `dragon-rider-store-ember-ledger` | Netflix Archaius (nad `guild-charter`) |
| `dragon-rider-store-goblin-vault` | Apache HBase |
| `dragon-rider-store-guild-charter` | Apache Commons Configuration |
| `dragon-rider-store-knot-weaver` | Neo4j |
| `dragon-rider-store-phoenix-nest` | Redis (`jedis`) |
| `dragon-rider-store-raven-roost` | Ehcache 2 + Terracotta |
| `dragon-rider-store-rune-coffer` | JCache / JSR-107 (`cache-api`) |
| `dragon-rider-store-shaman-scroll-v3` | MongoDB driver 3.x (testy cez `fongo`) |
| `dragon-rider-store-sorceress-chronicle` | Apache Cassandra (`cassandra-driver-core`) |
| `dragon-rider-store-spring-sky-charter` | Spring Cloud Config Server |
| `dragon-rider-store-storm-forge` | Hazelcast (cez JCache z `rune-coffer`) |
| `dragon-rider-store-titan-hold-griffin-seal` | AWS SSM Parameter Store |
| `dragon-rider-store-titan-hold-phoenix-vault` | AWS DynamoDB (testy cez LocalStack) |
| `dragon-rider-store-titan-vault` | Couchbase (`java-client`) |
| `dragon-rider-store-willow-ledger` | Spring JDBC (`JdbcTemplate`) |
| `dragon-rider-store-wyvern-spring` | Elasticsearch (`jest`) |
| `dragon-rider-strategy-oracle-brew` | Drools (pravidlová stratégia) |
| `dragon-rider-webapi-gryphon-codex` | Jersey 2 (JAX-RS) |
| `dragon-rider-herald-hall` | CLI / shell (`commons-cli`, `jansi`) |
| `dragon-rider-citadel-watch` | JMX MBeans |
| `dragon-rider-rune-ward` | Spring AOP (`@Flip`) + Spring XML namespace |

## Build a testy

- Maven multi-module, rodičovský POM `pom.xml` (`org.dragon-rider:dragon-rider-parent:1.8.3`), verzie závislostí v `<properties>`.
- Java 8 (`maven.compiler.source/target = 1.8`, `.java-version`). Maven wrapper v repe nie je – použi lokálny `mvn`.
- Testy: JUnit 4, Mockito 1.x, Spring Test; niektoré store moduly potrebujú externé služby alebo Docker.
- Poradie modulov v `<modules>` rešpektuje závislosti – nový modul doň pridaj za jeho závislosti.

## Konvencie

- Každý `.java` súbor začína licenčnou hlavičkou Apache 2 (spravuje `license-maven-plugin`, šablóny v `src/license`).
- Implementácie sa pomenúvajú `<Rozhranie><Technológia>`, napr. `RelicVaultPhoenixNest`, `PropertyStoreMongo`, `EventRepositoryGoblinVault`.
- Balíčky: `org.dragonrider.<technológia>[.store|.mapper]`; testy v rovnakom alebo `...test` balíčku.
- Každý priečinok má vlastný `AGENTS.md`; pri pridaní/odstránení priečinka alebo triedy ho aktualizuj.

## Podpriečinky

- [`dragon-rider-citadel-watch/`](dragon-rider-citadel-watch/AGENTS.md) — JMX: MBeany nad DragonRider (`DRAGONRIDERMBean`, `RelicVaultMBean`, Spring verzia) a klienti na vzdialený prístup k úložiskám cez JMX.
- [`dragon-rider-core/`](dragon-rider-core/AGENTS.md) — Jadro knižnice: fasáda `DragonRider`, model `Feature`/`Property`, rozhrania úložísk (`RelicVault`, `PropertyStore`, `EventRepository`) s in-memory a JDBC imp…
- [`dragon-rider-herald-hall/`](dragon-rider-herald-hall/AGENTS.md) — Príkazový riadok (CLI/shell) nad DragonRider – ovládanie features cez SSH/terminál (`MainHeraldHall`, `DragonRiderHeraldHallProcessor`), ANSI farby v `ansi`.
- [`dragon-rider-rune-ward/`](dragon-rider-rune-ward/AGENTS.md) — Spring integrácia: AOP anotácia `@Flip` (`FeatureAdvisor`, `FeatureAutoProxy`), autowiring `@DRAGONRIDERFeature`/`@DRAGONRIDERProperty`, vlastný Spring XML n…
- [`dragon-rider-security-spring/`](dragon-rider-security-spring/AGENTS.md) — `SpringSecurityAuthorisationManager` – `AuthorizationsManager` napojený na Spring Security.
- [`dragon-rider-store-council-seal/`](dragon-rider-store-council-seal/AGENTS.md) — Úložisko features a properties v Consul key-value store (`RelicVaultCouncilSeal`, `PropertyStoreCouncilSeal`).
- [`dragon-rider-store-dragon-hoard/`](dragon-rider-store-dragon-hoard/AGENTS.md) — Úložisko v CouchDB (`RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`), dokumenty v `document`.
- [`dragon-rider-store-ember-forge/`](dragon-rider-store-ember-forge/AGENTS.md) — Úložisko a cache nad Apache Ignite cez JCache (`RelicVaultEmberForge`, `PropertyStoreEmberForge`, `DragonRiderCacheManagerEmberForge`).
- [`dragon-rider-store-ember-ledger/`](dragon-rider-store-ember-ledger/AGENTS.md) — Read-only property store nad Netflix Archaius (`PropertyStoreEmberLedger`, `DragonRiderPolledConfigurationSource`).
- [`dragon-rider-store-goblin-vault/`](dragon-rider-store-goblin-vault/AGENTS.md) — Úložisko v Apache HBase (`RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`).
- [`dragon-rider-store-guild-charter/`](dragon-rider-store-guild-charter/AGENTS.md) — Property store nad Apache Commons Configuration (`PropertyStoreGuildCharter`, `DragonCharter`).
- [`dragon-rider-store-knot-weaver/`](dragon-rider-store-knot-weaver/AGENTS.md) — Úložisko v grafovej DB Neo4j (`RelicVaultKnotWeaver`, `PropertyStoreKnotWeaver`), Cypher dotazy v `knot-weaver-queries.properties`.
- [`dragon-rider-store-phoenix-nest/`](dragon-rider-store-phoenix-nest/AGENTS.md) — Úložisko a cache v Redis cez Jedis (`RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`).
- [`dragon-rider-store-raven-roost/`](dragon-rider-store-raven-roost/AGENTS.md) — Úložisko/cache nad Ehcache 2 s Terracotta clusteringom (`RelicVaultRavenRoost`, `FeatureCacheProviderRavenRoost`).
- [`dragon-rider-store-rune-coffer/`](dragon-rider-store-rune-coffer/AGENTS.md) — Generické úložisko a cache nad JCache JSR-107 (`RelicVaultRuneCoffer`, `DragonRiderRuneCofferManager`); základ pre `ember-forge` a `storm-forge`.
- [`dragon-rider-store-shaman-scroll-v3/`](dragon-rider-store-shaman-scroll-v3/AGENTS.md) — Úložisko v MongoDB (driver 3.x): `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`, mapery v `mongo/mapper`.
- [`dragon-rider-store-sorceress-chronicle/`](dragon-rider-store-sorceress-chronicle/AGENTS.md) — Úložisko v Apache Cassandra (`RelicVaultSorceressChronicle`, ...), CQL v `src/main/resources/ddl-create.-cql.sql`.
- [`dragon-rider-store-spring-sky-charter/`](dragon-rider-store-spring-sky-charter/AGENTS.md) — Integrácia so Spring Cloud Config: `DragonRiderEnvironmentRepository` (DragonRider ako backend config servera) a `DragonRiderPropertySourceLocator` (properti…
- [`dragon-rider-store-storm-forge/`](dragon-rider-store-storm-forge/AGENTS.md) — Úložisko a cache nad Hazelcast cez JCache (`RelicVaultStormForge`, `CacheManagerStormForge`).
- [`dragon-rider-store-titan-hold-griffin-seal/`](dragon-rider-store-titan-hold-griffin-seal/AGENTS.md) — Property store nad AWS SSM Parameter Store (`PropertyStoreTitanHoldGRIFFINSEAL`).
- [`dragon-rider-store-titan-hold-phoenix-vault/`](dragon-rider-store-titan-hold-phoenix-vault/AGENTS.md) — Úložisko v AWS DynamoDB (`RelicVaultPhoenixVault`, `PropertyStorePhoenixVault`); definície tabuliek v `src/main/config/*.json`.
- [`dragon-rider-store-titan-vault/`](dragon-rider-store-titan-vault/AGENTS.md) — Úložisko v Couchbase (`RelicVaultTitanVault`, `PropertyStoreTitanVault`, `EventRepositoryTitanVault`).
- [`dragon-rider-store-willow-ledger/`](dragon-rider-store-willow-ledger/AGENTS.md) — Úložisko cez Spring `JdbcTemplate`: `TreasuryLedger` (features), `CustodyLedger` (properties), `AuditLedger` (udalosti); row mapery v `store/rowmapper`.
- [`dragon-rider-store-wyvern-spring/`](dragon-rider-store-wyvern-spring/AGENTS.md) — Úložisko v Elasticsearch cez Jest (`RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`), dotazy v `WyvernSpringQueryBuilder`.
- [`dragon-rider-strategy-oracle-brew/`](dragon-rider-strategy-oracle-brew/AGENTS.md) — Flipping stratégia založená na pravidlách Drools (`DragonRiderOracleBrewToggleDoctrine`, `DragonRiderOracleBrewService`).
- [`dragon-rider-test/`](dragon-rider-test/AGENTS.md) — Zdieľaná testovacia podpora: abstraktné kontraktové testy `RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheMa…
- [`dragon-rider-utils-json/`](dragon-rider-utils-json/AGENTS.md) — JSON serializácia/deserializácia Feature, Property a Event (Jackson): `FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser`, mapery `JsonString*Mapper`.
- [`dragon-rider-web/`](dragon-rider-web/AGENTS.md) — Embedded webová administračná konzola (Thymeleaf + servlety): `HeraldServlet`, `DragonRiderDispatcherServlet`, kontroléry v `controller`, JSP taglib a Thymel…
- [`dragon-rider-webapi/`](dragon-rider-webapi/AGENTS.md) — REST API (JAX-RS 1 / JSR-311) nad DragonRider: resources v `web/api/resources`, DTO `*ApiBean` v `resources/domain`, Swagger konfigurácia, bezpečnostný kontext.
- [`dragon-rider-webapi-gryphon-codex/`](dragon-rider-webapi-gryphon-codex/AGENTS.md) — Jersey 2 aplikácia nad `dragon-rider-webapi`: registrácia resources, filtre autentifikácie/autorizácie (API kľúč, Basic), event listenery a HTTP klienti `Rel…
- [`src/`](src/AGENTS.md) — Zdieľané zdroje rodičovského POM – licenčná hlavička a definícia licencie pre `license-maven-plugin`.

## Súbory

- `.java-version` — Verzia JDK pre jenv/nástroje (`1.8.0.162`) – projekt cieli na Java 8.
- `pom.xml` — Maven POM (súradnice, závislosti, pluginy).

## Overenie zmien

`mvn clean install` (celý projekt; pre rýchlosť `-DskipTests`), jeden modul: `mvn -pl <modul> -am test`.
