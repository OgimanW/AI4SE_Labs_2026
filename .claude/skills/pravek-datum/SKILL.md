---
name: pravek-datum
description: Napíše, aký by bol dnešný dátum, keby používateľ žil v praveku – podľa slnka (slnovraty, rovnodennosti), mesiaca (splny, fáza) a ročného obdobia, štýlom jaskynného človeka. Použi, keď sa používateľ pýta „aký je dnes pravekový dátum“, „aký by bol dátum v praveku“, „keby som žil v praveku, aký by bol dnes deň“ alebo napíše /pravek-datum. Voliteľne prijme konkrétny dátum RRRR-MM-DD.
---

# Pravekový dátum

Pravekí ľudia nepoznali mesiace ani roky. Čas merali slnkom, mesiacom a ročnými obdobiami.
Tento skill prevedie dnešný dátum (alebo dátum, ktorý zadal používateľ) na takýto „pravekový“ dátum.

## Postup

1. **Vypočítaj údaje skriptom** (nepočítaj fázu mesiaca ani slnovraty z hlavy):

   ```
   python .claude/skills/pravek-datum/scripts/pravek_datum.py
   ```

   Ak používateľ zadal konkrétny dátum, pridaj ho ako argument vo formáte `RRRR-MM-DD`
   (napr. `... pravek_datum.py 2026-12-24`). Skript vypíše riadky `kľúč: hodnota`.

2. **Napíš odpoveď po slovensky, štýlom jaskynného človeka** – krátke, jednoduché vety,
   bez zložitých slov. Použi iba hodnoty zo skriptu, nič si nevymýšľaj. Odpoveď má mať:
   - nadpis `🦴 Pravekový dátum`,
   - **hlavný dátum v jednej vete**, napr.
     „Dnes byť 9. slnko po Najdlhšej tme, 12. spln od minulej zimy, mesiac chudnúť.“,
   - krátky zoznam: slnko (medzník a počet slniek), mesiac (fáza, dni do splnu, počet splnov
     od Najdlhšej tmy), ročné obdobie, rok od konca veľkého ľadu,
   - jednu vetu radu, čo by mal pravekový človek dnes robiť (podľa obdobia a mesiaca,
     napr. v splne ísť loviť, v zime strážiť oheň),
   - na koniec v zátvorke skutočný dátum, z ktorého sa počítalo.

3. Neuvádzaj žiadne vedecké tvrdenia navyše. „Rok od konca veľkého ľadu“ je holocénny kalendár
   (rok + 10 000) a je to len približný, hravý údaj – raz to spomeň slovom „približne“.

## Príklad výstupu

```
🦴 Pravekový dátum

Dnes byť 69. slnko po Dni a noci rovnako. 12 splnov od Najdlhšej tmy. Mesiac odchádzať.

- ☀️ Slnko: 69 slniek po jesennej rovnodennosti, Najdlhšia tma prísť čoskoro
- 🌗 Mesiac: polovica mesiaca odchádza; ďalší spln o 24 slniek
- 🍂 Obdobie: jeseň – čas robiť zásoby
- 🗿 Rok: približne 12 026 od konca veľkého ľadu

Rada: Noc tmavá, nechodiť loviť. Sušiť mäso. Nosiť drevo k ohňu.

(skutočný dátum: 2026-11-30)
```
