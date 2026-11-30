#!/usr/bin/env python3
"""Prevedie dnešný (alebo zadaný) dátum na „pravekový“ dátum.

Pravekí ľudia nemali kalendár s mesiacmi a rokmi. Čas merali podľa slnka
(slnovraty, rovnodennosti), mesiaca (splny) a ročných období. Skript vypočíta:

- posledný slnečný medzník (slnovrat / rovnodennosť) a koľko slniek (dní) odvtedy prešlo,
- fázu mesiaca a koľko splnov prešlo od zimného slnovratu,
- ročné obdobie,
- letopočet „od konca veľkého ľadu“ (holocénny kalendár: rok + 10 000).

Použitie:  python pravek_datum.py [RRRR-MM-DD]
Bez argumentu použije dnešný dátum. Len štandardná knižnica.
"""
from __future__ import annotations

import math
import sys
from datetime import date, datetime, timedelta, timezone

SYNODIC_MONTH = 29.530588853  # priemerná dĺžka lunárneho cyklu v dňoch
REF_NEW_MOON = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)  # známy nov

# Približné dátumy slnečných medzníkov (stačí na presnosť ±1 deň).
SUN_MARKERS = [  # (mesiac, deň, pravekový názov, ročné obdobie, ktoré začína)
    (3, 20, "Deň a noc rovnako veľké (jarná rovnodennosť)", "jar – čas, keď sa zem prebúdza"),
    (6, 21, "Najdlhšie slnko (letný slnovrat)", "leto – čas zberu a lovu"),
    (9, 22, "Deň a noc znova rovnaké (jesenná rovnodennosť)", "jeseň – čas robiť zásoby"),
    (12, 21, "Najdlhšia tma (zimný slnovrat)", "zima – čas sedieť pri ohni"),
]

MOON_PHASES = [
    "Mesiac spí (nov)",
    "Mesiac sa rodí (dorastajúci kosák)",
    "Polovica mesiaca rastie (prvá štvrť)",
    "Mesiac skoro plný (dorastajúci)",
    "Veľký mesiac (spln)",
    "Mesiac chudne (cúvajúci)",
    "Polovica mesiaca odchádza (posledná štvrť)",
    "Mesiac umiera (ubúdajúci kosák)",
]


def last_sun_marker(d: date) -> tuple[date, str, str]:
    """Posledný slnovrat/rovnodennosť, ktorý nastal v deň d alebo skôr."""
    candidates = []
    for year in (d.year - 1, d.year):
        for month, day, name, season in SUN_MARKERS:
            md = date(year, month, day)
            if md <= d:
                candidates.append((md, name, season))
    return max(candidates, key=lambda c: c[0])


def moon_age(dt: datetime) -> float:
    """Vek mesiaca v dňoch od posledného novu."""
    return ((dt - REF_NEW_MOON).total_seconds() / 86400) % SYNODIC_MONTH


def full_moons_between(start: datetime, end: datetime) -> int:
    """Počet splnov v intervale (start, end]."""
    def index(dt: datetime) -> float:
        return (dt - REF_NEW_MOON).total_seconds() / 86400 / SYNODIC_MONTH - 0.5

    return max(0, math.floor(index(end)) - math.floor(index(start)))


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # diakritika aj vo Windows konzole
    if len(sys.argv) > 1:
        d = date.fromisoformat(sys.argv[1])
    else:
        d = date.today()

    noon = datetime(d.year, d.month, d.day, 12, tzinfo=timezone.utc)
    end_of_day = noon + timedelta(hours=12)

    marker_date, marker_name, season = last_sun_marker(d)
    days_since_marker = (d - marker_date).days

    winter_year = d.year if d >= date(d.year, 12, 21) else d.year - 1
    winter_solstice = datetime(winter_year, 12, 21, 12, tzinfo=timezone.utc)
    full_moons = full_moons_between(winter_solstice, end_of_day)

    age = moon_age(noon)
    phase = MOON_PHASES[int(age / SYNODIC_MONTH * 8 + 0.5) % 8]
    days_to_full = (SYNODIC_MONTH / 2 - age) % SYNODIC_MONTH

    print(f"dnesny_datum: {d.isoformat()}")
    print(f"slnecny_meznik: {marker_name}")
    print(f"slnecny_meznik_datum: {marker_date.isoformat()}")
    print(f"slniek_od_meznika: {days_since_marker}")
    print(f"rocne_obdobie: {season}")
    print(f"faza_mesiaca: {phase}")
    print(f"vek_mesiaca_dni: {age:.1f}")
    print(f"dni_do_dalsieho_splnu: {days_to_full:.0f}")
    print(f"splnov_od_najdlhsej_tmy: {full_moons}")
    print(f"rok_od_konca_velkeho_ladu: {d.year + 10000}")


if __name__ == "__main__":
    main()
