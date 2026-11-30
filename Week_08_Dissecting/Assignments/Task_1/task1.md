# Task 1: Úprava system promptu

**Coding assistant:** Claude Code (desktop app, Code tab)

Claude Code má základný system prompt zabudovaný priamo v aplikácii, takže ho používateľ nemôže priamo prepísať. Upravuje ho cez súbor `CLAUDE.md`, ktorý sa automaticky pridáva ku každému promptu, alebo cez output styles. Vytvoril som globálny súbor `~\.claude\CLAUDE.md` s touto úpravou:

```markdown
- Vždy mi odpovedaj po slovensky.
- Na konci každej odpovede pridaj jednu vetu zhrnutia, ktorá začína „TL;DR:“.
```

Pred touto úlohou súbor `~\.claude\CLAUDE.md` neexistoval, takže zmenou je celý jeho obsah. Preto na screenshote `TASK 1 screenshot.png` nie je zvýraznená iba časť: celý zobrazený súbor je nový. Screenshot `screenshot po pridani system promptu.png` ukazuje, že úprava funguje (odpoveď po slovensky, na konci veta TL;DR).

Úprava platí pre všetky projekty a nechávam ju zapnutú až do konca zadania.
