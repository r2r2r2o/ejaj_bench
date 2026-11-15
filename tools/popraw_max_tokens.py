"""Podnosi `max_tokens` tam, gdzie limit nie pozwala zmieścić odpowiedzi z wyprowadzeniem.

Polityka (jedna, jawna):
    nowy_limit = max(obecny, round_w_gore(potrzeba * 1.25))

Dlaczego 1.25: potrzeba jest szacunkiem „akurat tyle, ile trzeba”, a model potrzebuje
zapasu na wariant ścieżki rozumowania. Nie podnosimy ponad 1.25× — budżet ma zostać
przewidywalny, a nie rozdmuchany.

Dlaczego NIE ruszamy limitów, które są wystarczające: podniesienie limitu nic nie
poprawia, a zwiększa koszt przebiegu. Zmieniamy tylko to, co faktycznie ucinało.

    python3 tools/popraw_max_tokens.py --dry-run          # pokaż plan
    python3 tools/popraw_max_tokens.py --dziedzina matematyka
    python3 tools/popraw_max_tokens.py --all              # wszystkie za ciasne
"""
from __future__ import annotations

import ast
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

KATALOG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "localbench", "tasks")
ZAOKRAGL = 50          # limity trzymamy w wielokrotnościach 50 — czytelniej w raportach


def w_gore(wartosc: int) -> int:
    return ((wartosc + ZAOKRAGL - 1) // ZAOKRAGL) * ZAOKRAGL


def plan(dziedziny: set[str] | None) -> list[dict]:
    from tools.audit_max_tokens import potrzeba
    from localbench.tasks import TASKS

    out = []
    for t in TASKS:
        if dziedziny and t.domain not in dziedziny:
            continue
        pot = potrzeba(t)
        if not pot:
            continue
        cel = w_gore(int(pot * 1.25))
        if cel > t.max_tokens:
            out.append({"key": t.key, "domain": t.domain, "level": t.level,
                        "stary": t.max_tokens, "nowy": cel, "potrzeba": pot})
    return out


def main(argv: list[str]) -> int:
    dziedziny = None
    if "--dziedzina" in argv:
        dziedziny = set(argv[argv.index("--dziedzina") + 1].split(","))
    elif "--all" not in argv:
        print("Podaj --dziedzina <lista> albo --all")
        return 2
    dry = "--dry-run" in argv

    zmiany = plan(dziedziny)
    if not zmiany:
        print("Nic do zmiany — wszystkie limity wystarczają.")
        return 0

    z_powodu = {}
    for z in zmiany:
        z_powodu.setdefault(z["domain"], []).append(z)
    print(f"Do zmiany: {len(zmiany)} zadań w {len(z_powodu)} dziedzinach")
    for d, lista in sorted(z_powodu.items(), key=lambda kv: -len(kv[1])):
        print(f"  {d:14s} {len(lista):3d}  (np. {lista[0]['key']}: "
              f"{lista[0]['stary']} → {lista[0]['nowy']})")
    if dry:
        print("\n(--dry-run — nic nie zapisano)")
        return 0

    # Podmieniamy `max_tokens=<stara>` TYLKO w bloku danego zadania — inaczej trafimy
    # w cudze zadanie o tej samej wartości.
    from localbench.tasks import TASKS
    poz = {t.key: t for t in TASKS}
    cel = {z["key"]: z for z in zmiany}
    zmienione = 0
    for plik in glob.glob(os.path.join(KATALOG, "*.py")):
        tekst = open(plik, encoding="utf-8").read()
        oryginal = tekst
        for key, z in cel.items():
            pozycja = tekst.find(f'key="{key}"')
            if pozycja < 0:
                continue
            nast = tekst.find("Task(", pozycja + 10)
            koniec = nast if nast > 0 else len(tekst)
            blok = tekst[pozycja:koniec]
            nowy_blok = re.sub(r"max_tokens=(\d+)", f"max_tokens={z['nowy']}", blok, count=1)
            if nowy_blok != blok:
                tekst = tekst[:pozycja] + nowy_blok + tekst[koniec:]
                zmienione += 1
        if tekst != oryginal:
            ast.parse(tekst)          # nie zapisujemy zepsutej składni
            open(plik, "w", encoding="utf-8").write(tekst)
            print(f"  zapisano {os.path.basename(plik)}")
    print(f"\nZmieniono {zmienione} zadań.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
