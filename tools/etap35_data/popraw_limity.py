# -*- coding: utf-8 -*-
"""Podnosi limity `max_tokens` tam, gdzie model realnie uderzal w sufit.

Podstawa: przebieg 20261111-214702, model bielik-1.5b-v3.0-instruct.
105 zadan mialo `finish_reason == "length"` i `tokens_out == max_tokens` = sufit.
93 z nich oceniono jako „brak: ...” — model nie zdazyl podac wymaganej tresci,
wiec punktacja byla zanizona przez limit, nie przez jakosc odpowiedzi.
90 z 105 odpowiedzi urywalo sie w polowie zdania lub slowa.

Zasada: zadaniom, ktore uderzyly w sufit, dajemy zapas x2 (zaokraglony w gore
do 50), ale nie wiecej niz MAX_LIMIT. Nie ruszamy zadan, ktore zmiescily sie
w limicie — ich limit jest czescia wymogu (np. „odpowiedz w 3 slowach”).
"""
from __future__ import annotations

import ast
import glob
import json
import re
import sys

sys.path.insert(0, "/home/user/llm-bench")

MAX_LIMIT = 2400          # tyle ustawia settings.max_tokens_quality jako globalny sufit


def _zapas(limit: int) -> int:
    """Nowy limit: podwojenie z zaokragleniem do 50, ograniczone do MAX_LIMIT."""
    nowy = int(-(-limit * 2 // 50)) * 50
    return min(nowy, MAX_LIMIT)


def klucze_do_poprawy() -> dict[str, tuple[int, int]]:
    """{klucz: (stary_limit, nowy_limit)} na podstawie wynikow przebiegu."""
    with open("/home/user/uploads/bench-20261111-214702.json", encoding="utf-8") as fh:
        dane = json.load(fh)

    from localbench.tasks import TASKS
    limity = {t.key: t.max_tokens for t in TASKS}

    wynik: dict[str, tuple[int, int]] = {}
    for t in dane["models"][0]["quality"]["tasks"]:
        klucz = t["key"]
        stary = limity.get(klucz)
        if stary is None:
            continue
        # sufit osiagniety: silnik przerwal z powodu dlugosci,
        # a liczba tokenow dochodzi do limitu zadania (z tolerancja 2)
        if t.get("finish_reason") != "length":
            continue
        if t["tokens_out"] < stary - 2:
            continue
        nowy = _zapas(stary)
        if nowy > stary:
            wynik[klucz] = (stary, nowy)
    return wynik


def main() -> int:
    poprawki = klucze_do_poprawy()
    print(f"zadan do poprawy: {len(poprawki)}")
    if not poprawki:
        return 0

    z_updatem = sum(1 for s, n in poprawki.values() for _ in [0] if n != s)
    print(f"z tego zmieni limit: {z_updatem}")

    # podmieniamy w plikach zadan: szukamy bloku Task(...) po kluczu
    pliki = glob.glob("/home/user/llm-bench/localbench/tasks/*.py")
    zmienione: dict[str, int] = {}
    nieznalezione: list[str] = []

    for plik in pliki:
        if plik.endswith("__init__.py") or plik.endswith("_uzupelnienia.py"):
            continue
        with open(plik, encoding="utf-8") as fh:
            tekst = fh.read()
        oryginal = tekst
        ile = 0

        for klucz, (stary, nowy) in poprawki.items():
            # znajdz pozycje klucza, potem max_tokens w tym samym bloku Task(...)
            wzorzec_klucza = re.compile(
                r'(key\s*=\s*["\']' + re.escape(klucz) + r'["\'])')
            m = wzorzec_klucza.search(tekst)
            if not m:
                continue
            # granica bloku: nastepne "Task(" albo koniec pliku
            start = tekst.rfind("Task(", 0, m.start())
            if start < 0:
                start = m.start()
            koniec = tekst.find("Task(", m.end())
            if koniec < 0:
                koniec = len(tekst)
            blok = tekst[start:koniec]
            wzorzec_mt = re.compile(r"(max_tokens\s*=\s*)" + str(stary) + r"(\s*[,)])")
            if not wzorzec_mt.search(blok):
                continue
            nowy_blok = wzorzec_mt.sub(r"\g<1>" + str(nowy) + r"\g<2>", blok, count=1)
            tekst = tekst[:start] + nowy_blok + tekst[koniec:]
            # usun klucz, zeby nie trafic drugi raz (klucze sa unikalne)
            poprawki[klucz] = (stary, nowy)
            ile += 1
            nieznalezione_flag = False
            _ = nieznalezione_flag

        if tekst != oryginal:
            ast.parse(tekst)
            with open(plik, "w", encoding="utf-8") as fh:
                fh.write(tekst)
            zmienione[plik.split("/")[-1]] = ile

    print("zmienione pliki:")
    for plik, ile in sorted(zmienione.items()):
        print(f"  {plik}: {ile}")

    # kto nie zostal znaleziony?
    pozostale = []
    for klucz in poprawki:
        znaleziony = False
        for plik in pliki:
            if plik.endswith("__init__.py"):
                continue
            with open(plik, encoding="utf-8") as fh:
                if f'"{klucz}"' in fh.read() or f"'{klucz}'" in fh.read():
                    znaleziony = True
                    break
        if not znaleziony:
            pozostale.append(klucz)
    if pozostale:
        print("nie znaleziono w plikach:", pozostale[:10])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
