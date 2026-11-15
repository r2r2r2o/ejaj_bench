# -*- coding: utf-8 -*-
"""Generator etap35_v.py z pliku danych w1.py (bez heredoca z polskim tekstem)."""
import ast
import sys

sys.path.insert(0, "/home/user/llm-bench/tools/etap35_data")
D = "/home/user/llm-bench/tools/etap35_data"
sys.path.insert(0, D)
from tagi_static import tagi
OUT = "/home/user/llm-bench/localbench/tasks/etap35_v.py"

ns = {}
exec(open(f"{D}/w1.py", encoding="utf-8").read(), ns)
V1 = list(ns["V1"])
exec(open(f"{D}/w3.py", encoding="utf-8").read(), ns)
V1 += list(ns["V2"])
print("zadan w danych:", len(V1))

NAGLOWEK = '''"""Etap 35 — część 2: piąte zadanie V w trzydziestu trzech dziedzinach.

Poziom V = `difficulty=4`. Etap 34 podniósł minimum do czterech zadań V; etap 35
podnosi je do PIĘCIU. Przy czterech jeden trafiony przypadek przesuwa wynik
dziedziny o 25 punktów procentowych, przy pięciu — o 20, więc wynik dziedziny
przestaje zależeć od jednego zadania.

Tematy nie powtarzają zadań V z etapów 29–34:

  wiedza            — ile waży litr powietrza
  rozumowanie       — wytarta liczba na tablicy (suma kontrolna)
  instrukcje        — trzy powody bez ani jednej cyfry
  kod               — czas letni gubi godzinę w terminie ważności
  debug             — błąd widoczny tylko pod obciążeniem (stan współdzielony)
  dane              — procenty, które nie sumują się do stu
  programowanie     — dwie blokady brane w różnej kolejności
  csharp            — `IEnumerable` wyliczany wielokrotnie
  angielski         — much/many, few/little
  typescript        — `never` i wyczerpujące sprawdzenie unii
  aws               — komunikat SQS wraca mimo przetworzenia
  terraform         — zależność ukryta w szablonie tekstowym
  json              — identyfikator 64-bitowy traci precyzję
  csv               — BOM psuje nazwę pierwszej kolumny
  rest              — klient ignoruje nagłówek ponowień
  bash              — `${x:-y}` a `${x-y}`
  llm               — temperatura a powtarzalność i format
  regex             — zachłanne i leniwe dopasowanie
  linux             — bit SUID na skrypcie
  javascript        — `null`, `undefined` i porównanie luźne
  msbuild           — cel wykonywany po kompilacji
  git               — wpis w gitignore nie działa dla śledzonego pliku
  fizyka            — woda w zwężeniu i równanie Bernoulliego
  prawdopodobieństwo — ile rzutów do pierwszej szóstki
  kryptografia      — stały wektor inicjujący w CBC
  wektory           — iloczyn wektorowy a pole trójkąta
  macierze          — transpozycja obrotu jako macierz odwrotna
  struktury_danych  — rekurencja a głębokość stosu
  narzędzia         — końcowy ukośnik w rsync
  logo              — `repcount` a licznik pętli
  c                 — `printf` czyta znak jako liczbę
  cpp               — `std::move` blokuje NRVO
  java              — obiekt znika ze zbioru (hashCode i mutacja)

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
def pierwsze_zdanie(txt):
    """`expect` = kanoniczna odpowiedz: pierwsze zdanie wzorca (krotki maja 6 pol)."""
    for konc in (". ", "? ", "! "):
        if konc in txt:
            return txt.split(konc, 1)[0].strip() + konc.strip()
    return txt[:200]


for k, rekord in enumerate(V1, 1):
    key, domain, title, prompt, groups, solution = rekord[:6]
    expect = rekord[6] if len(rekord) > 6 else pierwsze_zdanie(solution)
    g = ",\n                 ".join(repr(x) for x in groups)
    bloki.append(
        f"        Task(key={key!r}, domain={domain!r},\n"
        f"             difficulty=4,\n"
        f"             tags={tagi(domain)!r},\n"
        f"             title={title!r},\n"
        f"             prompt={prompt!r},\n"
        f"             max_tokens=950,\n"
        f"             evaluator=must_have([\n"
        f"                 {g},\n"
        f"             ]),\n"
        f"             solution={solution!r},\n"
        f"             expect={expect!r}),\n"
    )

src = NAGLOWEK + "".join(bloki) + STOP
ast.parse(src)
open(OUT, "w", encoding="utf-8").write(src)
print("zapisano", OUT, len(src), "znakow")
