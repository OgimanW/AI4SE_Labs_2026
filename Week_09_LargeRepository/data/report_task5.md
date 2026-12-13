# Úloha 5 – Hodnotenie odpovedí a porovnanie nastavení

Hodnotil som 16 odpovedí (4 nastavenia × 4 otázky) z priečinka `answers/` voči referenčným odpovediam
na snímkach `data/answers/Week_09_Answer_01–04.png`. Škála je 0–10. Podrobné zdôvodnenia sú v [ratings.json](ratings.json).

**Kritériá:**
- či odpoveď obsahuje kľúčovú myšlienku referencie (najväčšia váha),
- vecná správnosť voči kódu v repozitári (sporné tvrdenia som overil grepom),
- použiteľnosť riešenia,
- stručnosť.

## Čo jednotlivé nastavenia naozaj robili

Popis vychádza z prepisov session. Agent nemal k dispozícii samostatné nástroje na hľadanie a čítanie kódu,
takže **grep používal vo všetkých štyroch nastaveniach**. Nastavenia sa líšia v tom, čo okrem grepu smel a čo naozaj robil:

| Nastavenie | Príkazy s grep | Čítanie úsekov súborov (`sed -n`, `cat`) | Čítal `AGENTS.md` | Poznámka |
|---|---|---|---|---|
| 1 – základná | 23 | áno | nie | prvá verzia odpovedí |
| 2 – opravená verzia úlohy 1 | 15 | áno | nie | tá istá session ako 1, každé tvrdenie overené v kóde |
| 3 – AGENTS.md | 18 | áno | **áno** (7×) | čítal aj odpovede nastavenia 2 (pozri výhradu) |
| 4 – iba grep | 19 | **nie**, len kontext z grepu (`-A`, `-B`) | **nie** | kód videl iba cez nájdené riadky |

Zadanie uvádzalo nastavenia ako „základná, hrubá/neupravená, s `AGENTS.md`, s `AGENTS.md` a grep“. Skutočný priebeh
sa od toho líši v dvoch bodoch. Nastavenie 2 nebolo hrubou verziou, ale opravenou verziou nastavenia 1. Nastavenie 4
súbory `AGENTS.md` vôbec neotvorilo, takže v praxi išlo o „iba grep bez `AGENTS.md`“. Grep tam nebol nový nástroj,
ale jediný povolený spôsob, ako sa pozrieť do kódu.

## Výsledky

| Nastavenie | Q1 | Q2 | Q3 | Q4 | Priemer | Tokeny spolu | Čas (s) |
|---|---|---|---|---|---|---|---|
| 1 – základná (grep + čítanie súborov) | 8 | 8 | 6 | 9 | 7,75 | 2,05 M | 132 |
| 2 – opravená verzia úlohy 1 | 9 | 9 | 6 | 9 | 8,25 | 1,72 M | 98 |
| 3 – AGENTS.md + grep + čítanie súborov | 9 | 9 | 6 | **10** | **8,50** | 2,89 M | 123 |
| 4 – iba grep (bez AGENTS.md) | 8 | 6 | **7** | 9 | 7,50 | 1,71 M | 119 |

## Postrehy k otázkam

- **Q1 (`@Autowired` je null):** Všetky nastavenia správne zistili, že `HeraldServlet` vytvára provider cez
  `newInstance()` mimo Springu. Referenčné riešenie je `SpringBeanAutowiringSupport.processInjectionBasedOnCurrentContext(this)`.
  Nastavenia 2 a 3 ho majú ako hlavnú opravu. Nastavenie 4 ho spomína len okrajovo a nastavenie 1 ho nemá vôbec.
- **Q2 (feature per aplikácia):** Referencia navrhuje vlastnú `RevolvingDoctrine` so zoznamom aplikácií.
  Nastavenia 2 a 3 ju odporúčajú priamo. Nastavenie 1 ju uvádza až ako tretiu možnosť. Nastavenie 4 namiesto nej
  zneužíva `ClientFilterStrategy` a nesprávne tvrdí, že tabuľky vytvorí `autoCreate`.
- **Q3 (štýl tabuľky v konzole):** Toto je najslabšia otázka pre všetky nastavenia. Referencia hovorí, že bez úpravy
  zdrojového kódu (fork, build, PR) to nejde. Asistent vo všetkých nastaveniach navrhol hlavne prekrytie CSS na classpath.
  Je to technicky zdôvodnený workaround, ale nie je to riešenie z referencie. Fork / vlastný build spomína iba
  nastavenie 4, ktoré tiež ako jediné povedalo, že konzola nemá konfigurovateľný hook. Preto má najvyššie skóre.
- **Q4 (tabuľky sa nevytvoria):** Všetky nastavenia trafili referenciu (`createSchema()`). Nastavenie 3 je jediné,
  ktoré má správne všetky názvy tabuliek: `DRAGONRIDER_CUSTOM_PROPERTIES`, overené v `JdbcQueryBuilder`.

## Záver – najlepšie nastavenie

Najlepšie výsledky dosiahlo **nastavenie 3 – s využitím hierarchických `AGENTS.md`** (priemer 8,5/10).
Jeho agent však pri Q1 až Q3 čítal odpovede nastavenia 2 (pozri výhradu nižšie), takže náskok pred nastavením 2 je len orientačný.

Dôvody:
1. **Najvyššia vecná presnosť.** Vďaka `AGENTS.md` asistent rýchlo vedel, v ktorom module čo leží
   (napr. `TreasuryLedger` v `dragon-rider-store-willow-ledger`). Odpovede preto obsahujú správne odkazy a nemajú
   chyby, ktoré sa objavili inde: zlý názov tabuľky v nastaveniach 1 a 2, nesprávne tvrdenie o `autoCreate` v nastavení 4.
2. **Najlepšia zhoda s referenciou pri Q1, Q2 a Q4.** Hlavné odporúčanie je vždy to isté riešenie, aké dal autor
   knižnice. Navyše odpovede obsahujú užitočné postrehy navyše, napr. nesúlad názvov CSS súborov alebo nepoužitý `driverClass`.
3. **Odpovede sú určené pýtajúcemu sa.** Na rozdiel od nastavenia 4 v nich nie sú výpisy grep príkazov a sú
   v rovnakom jazyku ako otázka.

**Kompromis:** nastavenie 3 bolo najdrahšie (≈ 2,9 M tokenov, väčšina z cache), lebo načítavalo navyše
`AGENTS.md` súbory. Nastavenie 2 dosiahlo takmer rovnakú kvalitu (8,25) pri ≈ 40 % menšej spotrebe a najkratšom čase.
Ak je prioritou cena, je to rozumná alternatíva. Nastavenie 4 (iba grep, bez `AGENTS.md`) bolo najlacnejšie a jeho odpovede sú
najlepšie podložené dôkazmi (čísla riadkov). Úzky pohľad cez grep však pri otvorenej návrhovej otázke Q2 viedol
k horšiemu riešeniu.

### Výhrada: nastavenie 3 nebolo nezávislé

Pri kontrole prepisov session (ID sú v `results.json`) som overil, či agenti nevideli referenčné odpovede:

- **Referenčné screenshoty nevidel žiadny agent.** Nikto neotvoril `.png` súbor ani priečinok s referenciami a nikto
  nepoužil web. Charakteristické frázy z referencií (`processInjectionBasedOnCurrentContext`, `QuestDoctrine`,
  `grantedApplications`, `1.8-SNAPSHOT`) v repozitári `dragon-rider` nie sú, takže ich nemohli nájsť ani grepom.
- **Agent nastavenia 3 však pred odpoveďou na Q1, Q2 a Q3 prečítal odpovede nastavenia 2**
  (`answers/task2/q1.md`, `q2.md`, `q3.md`). Napríklad riešenie so `SpringBeanAutowiringSupport` pri Q1 má práve odtiaľ.
  Pri Q4 odpoveď nastavenia 2 nečítal.
- Nastavenie 2 bežalo zámerne v tej istej session ako nastavenie 1 a nadväzovalo naň (je to jeho opravená verzia).
- Nastavenie 4 si pozrelo len zoznam súborov v `answers/` a súhrn tokenov, ktorý text odpovedí neobsahuje.
  Jeho odpovede sú teda nezávislé.

**Dôsledok:** náskok nastavenia 3 pred nastavením 2 (8,50 vs. 8,25) nemožno pripísať len `AGENTS.md`.
Pri Q1 až Q3 dostal agent hotové odpovede nastavenia 2 a hlavne ich spresnil. Čistý prínos `AGENTS.md` je jasne
vidieť len pri Q4 (10 vs. 9: správne názvy tabuliek a presné odkazy na moduly). Nastavenie 3 hodnotím stále ako najlepšie,
ale rozdiel oproti nastaveniu 2 je v rámci tohto ovplyvnenia. Pri férovom opakovaní experimentu treba každé nastavenie
spustiť v novej session bez prístupu k priečinku `answers/`.

Spoločná slabina všetkých nastavení je Q3. Asistent sa vždy snažil nájsť riešenie v rámci existujúceho kódu
a nenavrhol „organizačné“ riešenie (fork a PR), ktoré odporučil autor knižnice.
