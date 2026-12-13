# -*- coding: utf-8 -*-
"""Generate hierarchical AGENTS.md files for every directory of the dragon-rider repo."""
import os
import re
import sys
import html

ROOT = os.path.abspath(sys.argv[1])
FNAME = "AGENTS.md"
SKIP_DIRS = {".git", "target", ".idea"}

# --------------------------------------------------------------------------------------
# Curated knowledge
# --------------------------------------------------------------------------------------
GLOSSARY = """| Názov v kóde | Význam |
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
| `DRAGONRIDERCacheManager` | Rozhranie cache vrstvy pred úložiskami (`DragonRiderCacheProxy`). |"""

TECH = """| Modul | Technológia (podľa závislostí v `pom.xml`) |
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
| `dragon-rider-rune-ward` | Spring AOP (`@Flip`) + Spring XML namespace |"""

MODULES = {
    "dragon-rider-core": ("Jadro knižnice: fasáda `DragonRider`, model `Feature`/`Property`, rozhrania úložísk "
                          "(`RelicVault`, `PropertyStore`, `EventRepository`) s in-memory a JDBC implementáciou, "
                          "flipping stratégie, audit, cache, XML parser konfigurácie a XSD schémy.",
                          "Všetky ostatné moduly závisia od core – zmena verejného API (najmä rozhraní v `core`, "
                          "`store`, `property/store`, `audit/repository`) sa prejaví vo všetkých store moduloch. "
                          "Pri zmene XML formátu uprav aj XSD v `src/main/resources` a `XmlParser`. "
                          "SQL schémy (`schema-ddl*.sql`) musia sedieť s `JdbcStoreConstants` / `JdbcQueryBuilder`."),
    "dragon-rider-test": ("Zdieľaná testovacia podpora: abstraktné kontraktové testy `RelicVaultTestSupport`, "
                          "`PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`, "
                          "asserty `AssertDragonRider` a testovacie dáta `test-dragon-rider-features.xml`.",
                          "Kód je v `src/main` (nie `src/test`), lebo ho ako závislosť so scope `test` používajú "
                          "ostatné moduly. Zmena `test-dragon-rider-features.xml` alebo `TestsDragonRiderConstants` "
                          "ovplyvní testy všetkých store modulov – pred zmenou pozri, kto ich dedí."),
    "dragon-rider-rune-ward": ("Spring integrácia: AOP anotácia `@Flip` (`FeatureAdvisor`, `FeatureAutoProxy`), "
                               "autowiring `@DRAGONRIDERFeature`/`@DRAGONRIDERProperty`, vlastný Spring XML namespace "
                               "(`springns-tags-1.4.xsd`, `META-INF/spring.handlers|schemas`) a placeholder `${...}` pre properties.",
                               "Zmena XML tagov vyžaduje súčasnú úpravu XSD, `DragonRiderNameSpaceHandler` aj "
                               "`META-INF/spring.schemas`. Testovacie balíčky `runeward/test/*` sú vzorové beany pre AOP scenáre."),
    "dragon-rider-herald-hall": ("Príkazový riadok (CLI/shell) nad DragonRider – ovládanie features cez SSH/terminál "
                                 "(`MainHeraldHall`, `DragonRiderHeraldHallProcessor`), ANSI farby v `ansi`.",
                                 "Výstup do konzoly ide cez `AnsiTerminal`; OS-špecifické veci v `util/OSUtil`."),
    "dragon-rider-citadel-watch": ("JMX: MBeany nad DragonRider (`DRAGONRIDERMBean`, `RelicVaultMBean`, Spring verzia) "
                                   "a klienti na vzdialený prístup k úložiskám cez JMX.",
                                   "ObjectName `org.dragon-rider.citadel-watch:type=DRAGONRIDER` je verejný kontrakt – nemeň ho."),
    "dragon-rider-web": ("Embedded webová administračná konzola (Thymeleaf + servlety): `HeraldServlet`, "
                         "`DragonRiderDispatcherServlet`, kontroléry v `controller`, JSP taglib a Thymeleaf dialekt, "
                         "statické zdroje (Bootstrap, jQuery, jqPlot) a i18n správy.",
                         "Šablóny sú vo `src/main/resources/views`, preklady v `dragon-rider-messages_*.properties` – "
                         "nový kľúč pridaj do všetkých jazykových súborov. Knižnice tretích strán v `static/js` neupravuj."),
    "dragon-rider-webapi": ("REST API (JAX-RS 1 / JSR-311) nad DragonRider: resources v `web/api/resources`, "
                            "DTO `*ApiBean` v `resources/domain`, Swagger konfigurácia, bezpečnostný kontext.",
                            "Zmena `*ApiBean` mení JSON kontrakt API a dotýka sa aj klientov v `dragon-rider-webapi-gryphon-codex` "
                            "(`RelicVaultHttp`, `PropertyStoreHttp`)."),
    "dragon-rider-webapi-gryphon-codex": ("Jersey 2 aplikácia nad `dragon-rider-webapi`: registrácia resources, filtre "
                                          "autentifikácie/autorizácie (API kľúč, Basic), event listenery a HTTP klienti "
                                          "`RelicVaultHttp`/`PropertyStoreHttp` (store, ktorý volá vzdialené REST API).",
                                          "Testy bežia na Grizzly test frameworku (`jersey-test-framework`)."),
    "dragon-rider-utils-json": ("JSON serializácia/deserializácia Feature, Property a Event (Jackson): "
                                "`FeatureJsonParser`, `PropertyJsonParser`, `EventJsonParser`, mapery `JsonString*Mapper`.",
                                "Používajú ho NoSQL store moduly na ukladanie ako JSON – zmena formátu rozbije už uložené dáta."),
    "dragon-rider-security-spring": ("`SpringSecurityAuthorisationManager` – `AuthorizationsManager` napojený na Spring Security.",
                                     "Malý modul; testy sú v `org.dragonrider.security.test`."),
    "dragon-rider-strategy-oracle-brew": ("Flipping stratégia založená na pravidlách Drools "
                                          "(`DragonRiderOracleBrewToggleDoctrine`, `DragonRiderOracleBrewService`).",
                                          "Testovacie pravidlá: `src/test/resources/*.drl`, `META-INF/kmodule.xml`."),
}

STORE_RULE = ("Store modul: implementuje kontrakty z `dragon-rider-core` (`RelicVault`, prípadne `PropertyStore`, "
              "`EventRepository`, `DRAGONRIDERCacheManager`). Testy dedia z `*TestSupport` v `dragon-rider-test` – "
              "nová implementácia musí prejsť celým kontraktovým testom. Konštanty (názvy tabuliek/kľúčov) sú v triede `*Constants`.")

STORE_DESC = {
    "council-seal": "Úložisko features a properties v Consul key-value store (`RelicVaultCouncilSeal`, `PropertyStoreCouncilSeal`). Testy používajú `embedded-consul`.",
    "dragon-hoard": "Úložisko v CouchDB (`RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`), dokumenty v `document`. Testy používajú Testcontainers (potrebný Docker).",
    "ember-forge": "Úložisko a cache nad Apache Ignite cez JCache (`RelicVaultEmberForge`, `PropertyStoreEmberForge`, `DragonRiderCacheManagerEmberForge`).",
    "ember-ledger": "Read-only property store nad Netflix Archaius (`PropertyStoreEmberLedger`, `DragonRiderPolledConfigurationSource`).",
    "goblin-vault": "Úložisko v Apache HBase (`RelicVaultGoblinVault`, `PropertyStoreGoblinVault`, `EventRepositoryGoblinVault`). Testy potrebujú bežiace HBase (`goblin-vault-site.xml`).",
    "guild-charter": "Property store nad Apache Commons Configuration (`PropertyStoreGuildCharter`, `DragonCharter`).",
    "knot-weaver": "Úložisko v grafovej DB Neo4j (`RelicVaultKnotWeaver`, `PropertyStoreKnotWeaver`), Cypher dotazy v `knot-weaver-queries.properties`.",
    "phoenix-nest": "Úložisko a cache v Redis cez Jedis (`RelicVaultPhoenixNest`, `PropertyStorePhoenixNest`, `EventRepositoryPhoenixNest`).",
    "raven-roost": "Úložisko/cache nad Ehcache 2 s Terracotta clusteringom (`RelicVaultRavenRoost`, `FeatureCacheProviderRavenRoost`).",
    "rune-coffer": "Generické úložisko a cache nad JCache JSR-107 (`RelicVaultRuneCoffer`, `DragonRiderRuneCofferManager`); základ pre `ember-forge` a `storm-forge`.",
    "shaman-scroll-v3": "Úložisko v MongoDB (driver 3.x): `RelicVaultMongo`, `PropertyStoreMongo`, `EventRepositoryMongo`, mapery v `mongo/mapper`. Testy cez in-memory `fongo`.",
    "sorceress-chronicle": "Úložisko v Apache Cassandra (`RelicVaultSorceressChronicle`, ...), CQL v `src/main/resources/ddl-create.-cql.sql`. Testy cez `cassandra-unit`.",
    "spring-sky-charter": "Integrácia so Spring Cloud Config: `DragonRiderEnvironmentRepository` (DragonRider ako backend config servera) a `DragonRiderPropertySourceLocator` (properties ako Spring PropertySource).",
    "storm-forge": "Úložisko a cache nad Hazelcast cez JCache (`RelicVaultStormForge`, `CacheManagerStormForge`).",
    "titan-hold-griffin-seal": "Property store nad AWS SSM Parameter Store (`PropertyStoreTitanHoldGRIFFINSEAL`).",
    "titan-hold-phoenix-vault": "Úložisko v AWS DynamoDB (`RelicVaultPhoenixVault`, `PropertyStorePhoenixVault`); definície tabuliek v `src/main/config/*.json`. Testy cez LocalStack.",
    "titan-vault": "Úložisko v Couchbase (`RelicVaultTitanVault`, `PropertyStoreTitanVault`, `EventRepositoryTitanVault`).",
    "willow-ledger": "Úložisko cez Spring `JdbcTemplate`: `TreasuryLedger` (features), `CustodyLedger` (properties), `AuditLedger` (udalosti); row mapery v `store/rowmapper`. Testy na HSQLDB.",
    "wyvern-spring": "Úložisko v Elasticsearch cez Jest (`RelicVaultWyvernSpring`, `PropertyStoreWyvernSpring`, `EventRepositoryWyvernSpring`), dotazy v `WyvernSpringQueryBuilder`.",
}
for k, v in STORE_DESC.items():
    MODULES["dragon-rider-store-" + k] = (v, STORE_RULE)

# Curated purposes for specific relative paths (overrides package-info)
PATHS = {
    "src": "Zdieľané zdroje rodičovského POM – licenčná hlavička a definícia licencie pre `license-maven-plugin`.",
    "src/license": "Konfigurácia licencií pre `license-maven-plugin` (`license.licenseResolver` v koreňovom `pom.xml`).",
    "src/license/apache_v2": "Text licencie Apache 2 a hlavička vkladaná na začiatok zdrojových súborov.",
    "dragon-rider-web/src/main/resources/views": "Thymeleaf HTML šablóny stránok administračnej konzoly (renderujú ich kontroléry z `org.dragonrider.web.controller`).",
    "dragon-rider-web/src/main/resources/static": "Statické zdroje konzoly servírované cez `StaticResourceController`: CSS, fonty, obrázky, JavaScript.",
    "dragon-rider-web/src/main/resources/static/js": "JavaScript konzoly: vlastné `dragon-rider.js`, `dragon-rider-client.js`, `base.js` + knižnice tretích strán (Bootstrap, DataTables, datetimepicker).",
    "dragon-rider-web/src/main/resources/static/js/jqplot": "Knižnica jqPlot (grafy pre audit/monitoring) – kód tretej strany.",
    "dragon-rider-web/src/main/resources/static/js/jqplot/plugins": "Pluginy jqPlot (renderery osí, koláčov, legend...) – kód tretej strany.",
    "dragon-rider-web/src/main/resources/static/js/jquery": "Knižnica jQuery (a jQuery UI) – kód tretej strany.",
    "dragon-rider-web/src/main/resources/static/css": "Štýly konzoly (Bootstrap + vlastné úpravy).",
    "dragon-rider-web/src/main/resources/static/font": "Ikonové fonty (glyphicons) pre Bootstrap.",
    "dragon-rider-web/src/main/resources/static/img": "Obrázky konzoly (logo, pozadia); podpriečinky podľa kategórie.",
    "dragon-rider-web/src/main/resources/static/img/db": "Ikony typov úložísk zobrazované na stránke s informáciami o store.",
    "dragon-rider-web/src/main/resources/static/img/flags": "Vlajky jazykov pre prepínač lokalizácie konzoly.",
    "dragon-rider-web/src/main/resources/static/img/icons": "Všeobecné UI ikony konzoly.",
    "dragon-rider-web/src/main/resources/static/img/secu": "Ikony bezpečnostných providerov (AuthorizationsManager).",
    "dragon-rider-web/src/main/resources/static/img/strategy": "Ikony flipping stratégií.",
    "dragon-rider-web/src/main/resources/META-INF": "Metadáta JAR – deskriptor JSP tag library.",
    "dragon-rider-web/src/main/resources/META-INF/tags": "TLD deskriptor JSP tagov `<dragon-rider:enable>` / `<dragon-rider:disable>` (triedy v `org.dragonrider.web.taglib`).",
}

SEG_HINT = {
    "store": "implementácie úložiska (RelicVault / PropertyStore / EventRepository)",
    "mapper": "mapovanie medzi doménovými objektmi a formátom úložiska",
    "it": "integračné testy (typicky vyžadujú bežiaci externý systém)",
    "exception": "výnimky",
    "utils": "pomocné triedy",
    "util": "pomocné triedy",
    "document": "dokumentové modely pre úložisko",
    "domain": "DTO objekty (API beany)",
    "filter": "servletové / JAX-RS filtre",
    "security": "bezpečnosť a autorizácia",
    "controller": "webové kontroléry",
    "rowmapper": "Spring JDBC `RowMapper` implementácie",
    "dto": "dátové prenosové objekty",
}

# --------------------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------------------
LICENSE_MARK = ("#%L", "Licensed under the Apache License", "Copyright (C)")


def read(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def clean_doc(block):
    lines = []
    for ln in block.splitlines():
        ln = ln.strip()
        ln = re.sub(r"^/\*\*?", "", ln)
        ln = re.sub(r"\*/$", "", ln)
        ln = re.sub(r"^\*", "", ln).strip()
        if ln.startswith("@"):
            break
        lines.append(ln)
    text = " ".join(l for l in lines if l)
    text = re.sub(r"\{@(?:link|code|linkplain)\s+([^}]+)\}", r"`\1`", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    if m and len(m.group(1)) > 15:
        text = m.group(1)
    if len(text) > 180:
        text = text[:177].rstrip() + "…"
    return text.replace("|", "\\|")


def javadocs(src):
    return [b for b in re.findall(r"/\*\*.*?\*/", src, re.S) if not any(x in b for x in LICENSE_MARK)]


TYPE_RE = re.compile(
    r"^[ \t]*((?:public|protected|private|abstract|final|static|sealed)\s+)*(class|interface|enum|@interface)\s+(\w+)([^{;]*)\{",
    re.M)


def parse_java(path):
    src = read(path)
    name = os.path.basename(path)
    if name == "package-info.java":
        docs = javadocs(src)
        return {"pkginfo": clean_doc(docs[0]) if docs else ""}
    pm = re.search(r"^\s*package\s+([\w.]+)\s*;", src, re.M)
    m = TYPE_RE.search(src)
    info = {"package": pm.group(1) if pm else "", "kind": "?", "name": name[:-5], "doc": "", "rel": "", "tests": 0}
    if m:
        mods = m.group(0)
        kind = m.group(2)
        kind_sk = {"class": "trieda", "interface": "rozhranie", "enum": "enum", "@interface": "anotácia"}[kind]
        if kind == "class" and re.search(r"\babstract\b", mods.split(kind)[0]):
            kind_sk = "abstraktná trieda"
        info["kind"] = kind_sk
        info["name"] = m.group(3)
        rest = re.sub(r"\s+", " ", m.group(4)).strip()
        rest = re.sub(r"<[^<>]*(<[^<>]*>[^<>]*)*>", "", rest)
        ext = re.search(r"extends\s+([\w.]+(?:\s*,\s*[\w.]+)*)", rest)
        imp = re.search(r"implements\s+([\w.]+(?:\s*,\s*[\w.]+)*)", rest)
        rel = []
        if ext:
            rel.append("extends " + ", ".join(f"`{x.strip()}`" for x in ext.group(1).split(",")))
        if imp:
            rel.append("implements " + ", ".join(f"`{x.strip()}`" for x in imp.group(1).split(",")))
        info["rel"] = "; ".join(rel)
        before = src[:m.start()]
        docs = javadocs(before)
        if docs and before.rfind(docs[-1]) > len(before) - len(docs[-1]) - 400:
            info["doc"] = clean_doc(docs[-1])
    info["tests"] = len(re.findall(r"@Test\b", src))
    return info


def describe_file(rel_dir, fname, full):
    low = fname.lower()
    ext = os.path.splitext(low)[1]
    if low == "pom.xml":
        return "Maven POM (súradnice, závislosti, pluginy)."
    if low in ("readme.md",):
        try:
            first = [l.strip("# ").strip() for l in read(full).splitlines() if l.strip() and not l.strip().startswith("<")][0]
        except IndexError:
            first = ""
        return f"Dokumentácia modulu – {first}".rstrip(" –")
    if low == "package-info.java":
        return "Javadoc balíčka (popis účelu balíčka)."
    if low == ".gitignore":
        return "Git ignore pravidlá."
    if low == ".java-version":
        return "Verzia JDK pre jenv/nástroje (`1.8.0.162`) – projekt cieli na Java 8."
    if low == ".springbeans":
        return "Konfigurácia Spring Tools (IDE), pre build nepodstatná."
    if low == ".todelete":
        return "Označovací súbor bez funkcie v builde (pravdepodobne pozostatok na zmazanie)."
    if ext == ".xsd":
        return "XML schéma konfiguračného formátu (verziovaná – staršie verzie nemaž, kvôli spätnej kompatibilite)."
    if ext == ".sql":
        return "SQL skript (schéma/dáta pre JDBC úložisko alebo testy)."
    if ext == ".drl":
        return "Drools pravidlá (testovacie)."
    if ext == ".tld":
        return "Deskriptor JSP tag library."
    if ext in (".ftl",):
        return "FreeMarker šablóna licenčnej hlavičky pre `license-maven-plugin`."
    if low == "header.txt":
        return "Text licenčnej hlavičky vkladanej do zdrojákov."
    if low == "license.txt":
        return "Plný text licencie Apache 2.0."
    if low == "licenses.properties":
        return "Zoznam licencií pre `license-maven-plugin`."
    if low == "manifest.mf":
        return "JAR manifest."
    if low in ("spring.handlers", "spring.schemas"):
        return "Registrácia vlastného Spring XML namespace (mapuje URI na handler/XSD)."
    if low == "spring.factories":
        return "Spring Boot auto-konfigurácia (zoznam konfiguračných tried)."
    if ext == ".properties":
        if "messages" in low:
            return "i18n správy konzoly" + (f" (jazyk `{low.split('messages')[1].strip('_.').replace('.properties','') or 'default'}`)." if "_" in low.split("messages")[1] else " (predvolený jazyk).")
        return "Properties konfigurácia."
    if low.startswith("logback"):
        return "Konfigurácia logovania (Logback)."
    if ext == ".xml":
        if low.startswith("applicationcontext") or "context" in low or low.startswith("springctx") or "provider" in low:
            return "Spring XML aplikačný kontext."
        if "dragon-rider" in low or "test-" in low:
            return "XML konfigurácia DragonRider (features/properties) – testovacie dáta."
        if low in ("kmodule.xml",):
            return "Drools KIE modul."
        if low == "index.xml":
            return "Maven site xdoc stránka."
        return "XML konfigurácia."
    if ext == ".json":
        return "JSON definícia (napr. tabuľky/dát)."
    if ext == ".vm":
        return "Velocity šablóna pre Maven site."
    if ext == ".html":
        if "views" in rel_dir:
            return "Thymeleaf šablóna stránky konzoly."
        return "HTML šablóna."
    if ext == ".css":
        return "Štýly."
    if ext == ".js":
        return "JavaScript."
    if ext == ".cmd":
        return "Windows skript pre spustenie (testy CLI)."
    return ""


ASSET_EXT = {".png", ".gif", ".jpg", ".ico", ".eot", ".svg", ".ttf", ".woff", ".woff2"}


def module_of(rel):
    if rel == ".":
        return None
    first = rel.split("/")[0]
    return first if first.startswith("dragon-rider-") else None


def java_ctx(rel):
    m = re.search(r"src/(main|test)/java(?:/(.*))?$", rel)
    if not m:
        return None
    return m.group(1), (m.group(2) or "").replace("/", ".")


# --------------------------------------------------------------------------------------
# Scan
# --------------------------------------------------------------------------------------
dirs = {}
for cur, subdirs, files in os.walk(ROOT):
    subdirs[:] = sorted(d for d in subdirs if d not in SKIP_DIRS)
    rel = os.path.relpath(cur, ROOT).replace("\\", "/")
    dirs[rel] = {"subdirs": subdirs[:], "files": sorted(f for f in files if f != FNAME)}

java = {}
pkginfo = {}
for rel, d in dirs.items():
    for f in d["files"]:
        if f.endswith(".java"):
            info = parse_java(os.path.join(ROOT, rel, f))
            if "pkginfo" in info:
                pkginfo[rel] = info["pkginfo"]
            else:
                java[(rel, f)] = info


def count_java(rel):
    return sum(1 for (r, _f) in java if r == rel or r.startswith(rel + "/") or rel == ".")


def purpose(rel):
    mod = module_of(rel)
    if rel == ".":
        return ("Koreň multi-module Maven projektu **DragonRider** (verzia 1.8.3, Java 8) – knižnica pre "
                "*feature toggles / feature flipping*: zapínanie a vypínanie funkcionalít za behu, obmedzenie na "
                "skupiny používateľov a vlastné stratégie prepínania.")
    if rel in PATHS:
        return PATHS[rel]
    if rel == mod:
        return MODULES.get(mod, ("Maven modul.", ""))[0]
    sub = rel[len(mod) + 1:] if mod else rel
    jc = java_ctx(rel)
    if jc:
        kind, pkg = jc
        scope = "produkčného" if kind == "main" else "testovacieho"
        if not pkg:
            return f"Koreň Java zdrojov {scope} kódu modulu `{mod}`."
        if rel in pkginfo and pkginfo[rel]:
            return f"Balíček `{pkg}` ({kind}): {pkginfo[rel]}"
        n_here = sum(1 for (r, _f) in java if r == rel)
        last = pkg.split(".")[-1]
        hint = SEG_HINT.get(last)
        if n_here == 0:
            return f"Medzistupeň balíčka `{pkg}` ({kind}) – obsahuje len podbalíčky."
        if kind == "test" or last == "test":
            base = f"Testy v balíčku `{pkg}`"
            return base + (f" – {hint}." if hint else ".")
        return f"Balíček `{pkg}` ({kind})" + (f" – {hint}." if hint else ".")
    if sub == "src":
        return f"Zdrojový strom modulu `{mod}` (štandardný Maven layout)."
    if sub == "src/main":
        return f"Produkčný kód a zdroje modulu `{mod}`."
    if sub == "src/test":
        return f"Testy modulu `{mod}` a ich zdroje."
    if sub == "src/main/resources":
        return f"Classpath zdroje modulu `{mod}` (balia sa do JAR-u)."
    if sub == "src/test/resources":
        return f"Testovacie classpath zdroje modulu `{mod}` (konfigurácie, testovacie dáta)."
    if sub.endswith("src/license"):
        return f"Šablóny licenčnej hlavičky pre modul `{mod}`."
    if sub.startswith("src/site"):
        return f"Podklady Maven site dokumentácie modulu `{mod}`."
    if sub == "src/main/config":
        return f"Pomocné konfiguračné súbory modulu `{mod}` (nie sú na classpath)."
    if sub.endswith("META-INF"):
        return "Metadáta (`META-INF`) na classpath."
    return f"Priečinok `{sub}` modulu `{mod}`."


def short(text):
    t = re.sub(r"\*\*", "", text)
    m = re.match(r"(.+?[.!?])(\s|$)", t)
    t = m.group(1) if m else t
    return t if len(t) <= 160 else t[:157] + "…"


def rules(rel):
    mod = module_of(rel)
    out = []
    jc = java_ctx(rel)
    sub = rel[len(mod) + 1:] if mod and rel != mod else ""
    if jc:
        kind, pkg = jc
        out.append("Zachovaj Apache 2 licenčnú hlavičku (`#%L ... #L%`) na začiatku každého nového `.java` súboru – pozri existujúce súbory.")
        out.append("Syntax Java 8 (žiadne `var`, records, text blocks, `List.of`).")
        if kind == "main":
            out.append("Názov balíčka je súčasť verejného API – presun/premenovanie tried rozbije závislé moduly; over cez `grep -r` v celom repe.")
        else:
            out.append("JUnit 4 (`org.junit.Test`, `@Before`, `@Ignore`). Testy úložísk dedia kontraktové testy z `dragon-rider-test`.")
            if pkg.endswith(".it") or ".it." in pkg:
                out.append("Integračné testy – môžu vyžadovať bežiaci externý server; pri lokálnom behu ich prípadne preskoč.")
    elif "resources" in sub:
        out.append("Súbory sú na classpath a odkazuje sa na ne názvom z kódu/testov – pred premenovaním over `grep -r \"<názov súboru>\"`.")
        if "static/js" in sub or "static/css" in sub or sub.endswith("static"):
            out.append("Minifikované a vendor súbory (jQuery, jqPlot, Bootstrap) neupravuj ručne; vlastná logika je v `dragon-rider*.js` a `base.js`.")
        if sub.endswith("views"):
            out.append("Thymeleaf atribúty (`th:*`) a i18n kľúče (`#{...}`) musia existovať v `dragon-rider-messages*.properties`.")
    if mod and rel == mod:
        out.append(MODULES.get(mod, ("", ""))[1])
    return [r for r in out if r]


def verify(rel):
    mod = module_of(rel)
    if rel == ".":
        return "`mvn clean install` (celý projekt; pre rýchlosť `-DskipTests`), jeden modul: `mvn -pl <modul> -am test`."
    if mod:
        return f"Z koreňa repa: `mvn -pl {mod} -am test`" + (" (jednu triedu: `-Dtest=NazovTestu -DfailIfNoTests=false`)." if java_ctx(rel) else ".")
    return "Z koreňa repa: `mvn validate`."


def link_up(rel):
    if rel == ".":
        return ""
    parts = rel.split("/")
    crumbs = []
    depth = len(parts)
    crumbs.append(f"[dragon-rider]({'../' * depth}{FNAME})")
    for i, p in enumerate(parts[:-1]):
        up = depth - i - 1
        crumbs.append(f"[{p}]({'../' * up}{FNAME})")
    crumbs.append(f"**{parts[-1]}**")
    return " › ".join(crumbs)


def render(rel):
    d = dirs[rel]
    title = "dragon-rider" if rel == "." else rel
    L = [f"# AGENTS.md — `{title}`", ""]
    if rel != ".":
        L += [f"Cesta: {link_up(rel)}", "",
              "> Platia všetky pravidlá z nadradených `AGENTS.md` (najmä koreňového). Tento súbor dopĺňa len to, čo je špecifické pre tento priečinok.", ""]
    L += ["## Účel", "", purpose(rel), ""]

    if rel == ".":
        L += ["## Architektúra", "",
              "- `dragon-rider-core` – jadro (fasáda, model, rozhrania úložísk, stratégie, audit, cache). Všetko ostatné závisí od neho.",
              "- `dragon-rider-test` – zdieľané kontraktové testy pre úložiská (používa sa ako test závislosť).",
              "- `dragon-rider-store-*` – implementácie úložísk pre konkrétne technológie (tabuľka nižšie).",
              "- Integrácie: `rune-ward` (Spring AOP/namespace), `security-spring`, `citadel-watch` (JMX), `herald-hall` (CLI), `strategy-oracle-brew` (Drools).",
              "- Web: `dragon-rider-web` (admin konzola), `dragon-rider-webapi` (REST, JAX-RS 1), `dragon-rider-webapi-gryphon-codex` (Jersey 2 + HTTP klient), `dragon-rider-utils-json` (JSON).",
              "", "## Slovník (doménové názvy v kóde)", "", GLOSSARY, "",
              "## Moduly a technológie", "",
              "Fantasy názvy modulov zakrývajú použitú technológiu; mapovanie je odvodené zo závislostí:", "", TECH, "",
              "## Build a testy", "",
              "- Maven multi-module, rodičovský POM `pom.xml` (`org.dragon-rider:dragon-rider-parent:1.8.3`), verzie závislostí v `<properties>`.",
              "- Java 8 (`maven.compiler.source/target = 1.8`, `.java-version`). Maven wrapper v repe nie je – použi lokálny `mvn`.",
              "- Testy: JUnit 4, Mockito 1.x, Spring Test; niektoré store moduly potrebujú externé služby alebo Docker.",
              "- Poradie modulov v `<modules>` rešpektuje závislosti – nový modul doň pridaj za jeho závislosti.",
              "", "## Konvencie", "",
              "- Každý `.java` súbor začína licenčnou hlavičkou Apache 2 (spravuje `license-maven-plugin`, šablóny v `src/license`).",
              "- Implementácie sa pomenúvajú `<Rozhranie><Technológia>`, napr. `RelicVaultPhoenixNest`, `PropertyStoreMongo`, `EventRepositoryGoblinVault`.",
              "- Balíčky: `org.dragonrider.<technológia>[.store|.mapper]`; testy v rovnakom alebo `...test` balíčku.",
              "- Každý priečinok má vlastný `AGENTS.md`; pri pridaní/odstránení priečinka alebo triedy ho aktualizuj.",
              ""]

    if rel != "." and module_of(rel) == rel:
        pom = os.path.join(ROOT, rel, "pom.xml")
        if os.path.exists(pom):
            src = read(pom)
            body = re.sub(r"<(build|dependencyManagement|profiles|parent)>.*?</\1>", "", src, flags=re.S)
            deps = []
            for blk in re.findall(r"<dependency>(.*?)</dependency>", body, re.S):
                a = re.search(r"<artifactId>([^<]+)", blk)
                s = re.search(r"<scope>([^<]+)", blk)
                if a and a.group(1) not in [x[0] for x in deps]:
                    deps.append((a.group(1), s.group(1) if s else "compile"))
            if deps:
                L += ["## Závislosti (z `pom.xml`)", ""]
                cdeps = [a for a, s in deps if s != "test"]
                L += ["- " + (", ".join(f"`{a}`" for a in cdeps) if cdeps else "(žiadne compile závislosti mimo parent POM)")]
                tdeps = [a for a, s in deps if s == "test"]
                if tdeps:
                    L += ["- test: " + ", ".join(f"`{a}`" for a in tdeps)]
                L += [""]
        n = count_java(rel)
        L += [f"Modul obsahuje {n} Java súborov.", ""]

    if d["subdirs"]:
        L += ["## Podpriečinky", ""]
        for s in d["subdirs"]:
            crel = s if rel == "." else f"{rel}/{s}"
            L.append(f"- [`{s}/`]({s}/{FNAME}) — {short(purpose(crel))}")
        L.append("")

    files = d["files"]
    jfiles = [f for f in files if f.endswith(".java") and f != "package-info.java"]
    assets = [f for f in files if os.path.splitext(f.lower())[1] in ASSET_EXT]
    others = [f for f in files if f not in jfiles and f not in assets]
    if jfiles:
        L += ["## Java typy", "", "| Súbor | Druh | Vzťahy | Popis |", "|---|---|---|---|"]
        for f in jfiles:
            i = java[(rel, f)]
            desc = i["doc"]
            if i["tests"]:
                desc = (desc + " " if desc else "") + f"({i['tests']}× `@Test`)"
            L.append(f"| `{f}` | {i['kind']} | {i['rel'] or '—'} | {desc or '—'} |")
        L.append("")
    if others:
        L += ["## Súbory", ""]
        for f in others:
            desc = describe_file(rel, f, os.path.join(ROOT, rel, f))
            L.append(f"- `{f}`" + (f" — {desc}" if desc else ""))
        L.append("")
    if assets:
        L += ["## Binárne zdroje", "", f"{len(assets)} súborov (obrázky/fonty): " + ", ".join(f"`{a}`" for a in assets), ""]
    if not d["subdirs"] and not files:
        L += ["Priečinok je prázdny.", ""]

    rl = rules(rel)
    if rl:
        L += ["## Pravidlá pre agentov", ""] + [f"- {r}" for r in rl] + [""]
    L += ["## Overenie zmien", "", verify(rel), ""]
    return "\n".join(L)


count = 0
for rel in dirs:
    path = os.path.join(ROOT, rel, FNAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render(rel))
    count += 1
print("written", count, "of", len(dirs), "dirs")
