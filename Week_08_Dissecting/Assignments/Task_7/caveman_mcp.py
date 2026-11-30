"""Caveman MCP server - prekladá text do pravekej caveman reči.

Jeden nástroj: to_caveman.
Spustenie (stdio): python caveman_mcp.py
"""

import random
import re

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("caveman")

# Zdvorilosti a výplňové slová, ktoré caveman nepozná.
FRAZY_PREC = [
    "mohol by si", "mohla by si", "mohli by ste", "mohol by ste",
    "bol by si taký láskavý a", "keby si mohol", "keby si mohla",
    "rád by som", "rada by som", "chcel by som", "chcela by som",
    "ak môžeš", "ak by si mohol", "ak by si mohla",
]
SLOVA_PREC = {
    "prosím", "prosim", "ďakujem", "dakujem", "mi", "si", "by", "veľmi",
    "naozaj", "vlastne", "proste", "asi", "teda", "trochu", "len",
    "tento", "táto", "toto", "tieto", "ten", "tá", "to", "že", "aby",
    "však", "predsa", "ťa", "poprosiť", "poprosil", "poprosila", "nejako", "možno", "pekne", "hneď", "rýchlo",
}

# Nepravidelné rozkazovacie tvary.
ROZKAZ = {
    "povedať": "povedz", "nájsť": "nájdi", "ísť": "choď", "písať": "píš",
    "napísať": "napíš", "pozrieť": "pozri", "spraviť": "sprav",
    "urobiť": "urob", "opraviť": "oprav", "vysvetliť": "vysvetli",
    "spustiť": "spusti", "zmazať": "zmaž", "ukázať": "ukáž",
    "pomôcť": "pomôž", "dať": "daj", "vziať": "vezmi", "čítať": "čítaj",
    "prečítať": "prečítaj", "skúsiť": "skús", "pridať": "pridaj",
}

VYKRIKY = ["Unga bunga!", "Ugh!", "Unga!", "Bunga!", "Hmpf!"]


def _rozkaz(slovo: str) -> str:
    """Neurčitok -> rozkazovací spôsob (skontrolovať -> skontroluj)."""
    nizke = slovo.lower()
    if nizke in ROZKAZ:
        return ROZKAZ[nizke]
    if nizke.endswith("ovať"):
        return nizke[:-4] + "uj"
    if nizke.endswith("ať") or nizke.endswith("äť"):
        return nizke[:-2] + "aj"
    if nizke.endswith("iť") or nizke.endswith("ieť"):
        return re.sub(r"i?e?ť$", "", nizke)
    return slovo


def _veta(slova: list[str], max_slov: int) -> str:
    slova = [_rozkaz(s) if s.lower().endswith("ť") else s for s in slova]
    slova = slova[:max_slov]
    veta = " ".join(slova)
    return veta[:1].upper() + veta[1:] + "."


@mcp.tool()
def to_caveman(text: str, max_slov: int = 5, unga_bunga: bool = True) -> str:
    """Prelož slovenský text do caveman reči: krátke holé vety, žiadne zdvorilosti.

    Args:
        text: Pôvodný text.
        max_slov: Najviac slov v jednej vete (predvolene 5).
        unga_bunga: Pridať na koniec pravekový výkrik.
    """
    t = text.lower()
    for fraza in FRAZY_PREC:
        t = t.replace(fraza, " ")

    # Rozdelenie na úseky podľa interpunkcie a spojky "a".
    useky = re.split(r"[.,;:!?\n]+|\s+a\s+|\s+alebo\s+|\s+ale\s+", t)
    vety: list[list[str]] = []
    for usek in useky:
        slova = [s for s in re.findall(r"[\wáäčďéíĺľňóôŕšťúýž-]+", usek)
                 if s not in SLOVA_PREC]
        if not slova:
            continue
        # Osamotené slovo (napr. "povedať") spoj s ďalším úsekom.
        if vety and len(vety[-1]) == 1:
            vety[-1].extend(slova)
        else:
            vety.append(slova)

    if not vety:
        return "Ugh? Caveman nerozumie."

    vysledok = " ".join(_veta(v, max_slov) for v in vety)
    if unga_bunga:
        vysledok += " " + random.choice(VYKRIKY)
    return vysledok


if __name__ == "__main__":
    mcp.run()
