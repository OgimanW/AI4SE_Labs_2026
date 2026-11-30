# Task 4: Vlastný profil

**Coding assistant:** Claude Code (desktop app, Code tab)

Claude Code nemá klasické profily alebo módy, medzi ktorými by sa prepínalo cez dropdown a v ktorých by sa nastavoval system prompt, model a temperature. Najbližšou alternatívou sú **custom subagenti**: každý je jeden `.md` súbor, ktorý v hlavičke určuje meno, popis, model a povolené nástroje a pod ňou obsahuje vlastný system prompt. (Ďalšie alternatívy: *output styles* menia hlavný system prompt celej session a CLI prepínače `--model`, `--append-system-prompt` a `--settings` umožňujú spúšťať Claude Code s rôznymi nastaveniami.)

Vytvoril som globálneho subagenta `~\.claude\agents\caveman.md`, ktorý vysvetľuje kód krátkymi pravekými vetami („Skontroluj kód. Nájdi chybu.“):

- **model:** `sonnet`
- **tools:** `Read, Grep, Glob` (iba číta, nič nemení)
- **system prompt:** pravidlá caveman reči a príklady

**Obmedzenie:** temperature (ani top_p a pod.) sa v Claude Code nastaviť nedá, je dostupná iba pri priamom volaní Claude API.

Subagent ostáva zapnutý až do konca zadania.
