# -*- coding: utf-8 -*-
"""Generator etap35_u.py z pliku danych w2.py."""
import ast
import sys

sys.path.insert(0, "/home/user/llm-bench/tools/etap35_data")
D = "/home/user/llm-bench/tools/etap35_data"
sys.path.insert(0, D)
from tagi_static import tagi
OUT = "/home/user/llm-bench/localbench/tasks/etap35_u.py"

ns = {}
exec(open(f"{D}/w2.py", encoding="utf-8").read(), ns)
U1 = list(ns["U1"])
for plik, nazwa in (("w4.py", "U2"), ("w5.py", "U3"), ("w6.py", "OSTATNIE")):
    exec(open(f"{D}/{plik}", encoding="utf-8").read(), ns)
    U1 += list(ns[nazwa])
print("zadan w danych:", len(U1))

NAGLOWEK = '''"""Etap 35 — część 3: piąte zadanie U w trzydziestu dwóch dziedzinach.

Poziom U = `difficulty=5`. Etap 34 podniósł minimum do czterech zadań U; etap 35
podnosi je do PIĘCIU. Zadania U wymagają rozumowania wieloetapowego: nie pytają
o nazwę pojęcia, ale o to, co się dzieje w konkretnej sytuacji i dlaczego.

Tematy dobrane tak, by nie powtarzać zadań U z etapów 29–34: doba gwiazdowa,
sprzeczne etykiety, cache z czasem w kluczu, blokada trzymana przez `await`,
kontrawariancja parametrów w TypeScript, polityka zaufania roli IAM, `moved`
w Terraformie, podpowłoka w pętli `while read`, brak widoczności pola między
wątkami, cykl `shared_ptr`.

Reguły z etapów 29–34: grupa `must_have` nie może trafiać w słowa promptu,
nie może być pusta w rozwiązaniu, a rozwiązanie musi dawać 1,00.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
'''

STOP = '''    ]
    register(zadania)
'''

bloki = []
for key, domain, title, prompt, groups, solution in U1:
    g = ",\n                 ".join(repr(x) for x in groups)
    bloki.append(
        f"        Task(key={key!r}, domain={domain!r},\n"
        f"             difficulty=5,\n"
        f"             tags={tagi(domain)!r},\n"
        f"             title={title!r},\n"
        f"             prompt={prompt!r},\n"
        f"             max_tokens=1100,\n"
        f"             evaluator=must_have([\n"
        f"                 {g},\n"
        f"             ]),\n"
        f"             solution={solution!r}),\n"
    )

src = NAGLOWEK + "".join(bloki) + STOP
ast.parse(src)
open(OUT, "w", encoding="utf-8").write(src)
print("zapisano", OUT, len(src), "znakow")
