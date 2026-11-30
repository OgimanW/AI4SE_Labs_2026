# Úloha 5 – Nový skill: pravekový dátum

**Coding asistent:** Claude Code (desktopová aplikácia, záložka Code).
**Skill:** [`.claude/skills/pravek-datum/`](../../../.claude/skills/pravek-datum/SKILL.md)

## Kde sú skilly v Claude Code

Claude Code hľadá projektové skilly v priečinku `.claude/skills/` v koreni repozitára. Každý skill
má vlastný priečinok a v ňom povinný súbor `SKILL.md`. Ten začína YAML hlavičkou s poľami
`name` a `description`, podľa ktorých agent spozná, kedy skill použiť. Pod hlavičkou sú inštrukcie.
Skill môže obsahovať aj pomocné súbory (skripty, šablóny), na ktoré sa `SKILL.md` odvoláva.
Skill sa dá spustiť aj ručne ako slash príkaz `/pravek-datum`.

```
.claude/skills/pravek-datum/
├── SKILL.md                 hlavička (name, description) + postup a príklad výstupu
└── scripts/pravek_datum.py  výpočet slnovratov, fázy mesiaca a počtu splnov
```

## Čo skill robí

Napíše, aký by bol dnešný dátum, keby som žil v praveku. Pravekí ľudia nepoznali mesiace ani
roky, preto sa dátum vyjadruje cez:

- počet slniek (dní) od posledného slnovratu alebo rovnodennosti,
- fázu mesiaca a počet splnov od zimného slnovratu („Najdlhšej tmy“),
- ročné obdobie,
- rok „od konca veľkého ľadu“ (holocénny kalendár, rok + 10 000).

Výpočty robí Python skript (iba štandardná knižnica), aby agent nepočítal fázu mesiaca z hlavy.
Agent potom z výsledkov napíše krátku odpoveď štýlom jaskynného človeka. Voliteľne sa dá zadať
konkrétny dátum (`RRRR-MM-DD`).

## Overenie

Skript som spustil pre 30. 11. 2026, 24. 12. 2026 a 3. 1. 2026. Splny 3. 1. 2026 a 24. 12. 2026
aj počet 12 splnov od zimného slnovratu 2025 zodpovedajú skutočnému lunárnemu kalendáru.
