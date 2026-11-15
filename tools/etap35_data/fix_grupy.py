# -*- coding: utf-8 -*-
"""Dodaje brakujace grupy (do minimum 5 dla V, 6 dla U) w szesciu zadaniach."""
import ast
import pprint

D = "/home/user/llm-bench/tools/etap35_data"

# key -> (nazwa_zmiennej, plik, nowe_grupy)
DODATKI = {
    "csv-u-przyrost-wierszy": ("U2", "w4.py", [
        ["idempotent", "powtórzone uruchomienie", "powtorzone uruchomienie"],
        ["ograniczeni", "unique", "klucz obcy", "wymusić go"],
    ]),
    "hurtownia-v-scd2-a-raport": ("V1", "w1.py", [
        ["test kontrolny", "liczba wierszy powinna", "liczba transakcji"],
    ]),
    "hurtownia-u-data-a-strefa": ("U2", "w4.py", [
        ["umowa biznesowa", "umowa"],
        ["w jednym miejscu", "jednym miejscu", "nie w każdym zapytaniu", "zapytaniu"],
    ]),
    "olap-v-join-a-gwiazda": ("V1", "w1.py", [
        ["miary", "osobnych zapytaniach", "osobne zapytanie", "raportu"],
    ]),
    "olap-u-liczba-a-srednia": ("U2", "w4.py", [
        ["ta sama zasada", "procent", "wskaźnik"],
        ["przechodzenie", "spójne", "spojne", "w górę", "w gore"],
    ]),
    "xml-u-schema-a-typ": ("U2", "w4.py", [
        ["dokument jest poprawnie zbudowany", "poprawnie zbudowany"],
        ["porównać xmlns", "porownac xmlns", "kolejność w sequence", "kolejnosc w sequence"],
    ]),
}

for klucz, (nazwa, plik, nowe_grupy) in DODATKI.items():
    P = f"{D}/{plik}"
    ns = {}
    exec(open(P, encoding="utf-8").read(), ns)
    dane = [list(t) for t in ns[nazwa]]
    for t in dane:
        if t[0] != klucz:
            continue
        g = [list(x) for x in t[4]]
        przed = len(g)
        g += [list(x) for x in nowe_grupy]
        t[4] = g
        print(f"{klucz}: {przed} -> {len(g)} grup")
    linie = ["# -*- coding: utf-8 -*-", '"""Dane etapu 35."""', "", f"{nazwa} = ["]
    for t in dane:
        linie.append("    (")
        for pole in t:
            linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
        linie.append("    ),")
    linie.append("]")
    src = "\n".join(linie) + "\n"
    ast.parse(src)
    open(P, "w", encoding="utf-8").write(src)
