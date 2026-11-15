# -*- coding: utf-8 -*-
"""Poprawka: rozum-u-trzy-puszki bylo niespojne — podmiana na klasyczna zagadke."""
import pprint

D = "/home/user/llm-bench/tools/etap35_data"
ns = {}
exec(open(f"{D}/w2.py", encoding="utf-8").read(), ns)
U1 = [list(t) for t in ns["U1"]]

NOWE = (
    "rozum-u-trzy-etykiety",
    "rozumowanie",
    "Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)",
    "Są trzy pudełka: jedno z samymi jabłkami, jedno z samymi pomarańczami, jedno z jednymi i "
    "drugimi. Wszystkie trzy etykiety są błędne. Wolno wyjąć jeden owoc z jednego pudełka. "
    "Z którego pudełka wyjąć i jak po tym jednym owocu ustalić zawartość wszystkich trzech?",
    [["jabłka i pomarańcze", "jablka i pomarancze", "mieszan", "etykiet", "etykieta"],
     ["jeden owoc", "jednego owocu", "po jednym", "wystarczy jeden"],
     ["błędn", "bledn", "fałsz", "falsz", "nie jest prawdziw"],
     ["pozostał", "dwóch pozostałych", "dwoch pozostalych", "wnioskuj", "jednoznaczn"]],
    "Owoc trzeba wyjąć z pudełka oznaczonego JABŁKA I POMARAŃCZE. Ponieważ wszystkie etykiety "
    "są BŁĘDNE, w tym pudełku na pewno NIE ma mieszanki — są w nim wyłącznie jabłka albo "
    "wyłącznie pomarańcze. Jeden owoc rozstrzyga: jeśli wyjmiemy jabłko, to pudełko zawiera "
    "same jabłka. Wtedy pudełko z etykietą „pomarańcze” nie może zawierać pomarańczy (etykieta "
    "błędna) ani samych jabłek (te już są) — więc jest to MIESZANKA, a pudełko z etykietą "
    "„jabłka” zawiera same pomarańcze. Wystarczy JEDEN owoc, bo etykiety mówią, czego w "
    "pudełku NIE MA. Wybór innego pudełka nie daje tej pewności: w pudełku „jabłka” mogą być "
    "same pomarańcze albo mieszanka, więc jeden owoc nie rozstrzyga, a w „pomarańczach” "
    "analogicznie. Kluczem jest pudełko, którego etykieta wyklucza dwie możliwości naraz.",
)

for i, t in enumerate(U1):
    if t[0] == "rozum-u-trzy-puszki":
        U1[i] = list(NOWE)
        print("podmieniono na:", NOWE[0])

linie = ["# -*- coding: utf-8 -*-",
         '"""Dane etapu 35, czesc U — 32 zadania (krotki 6-polowe).',
         "",
         "Format: (key, domain, title, prompt, groups, solution)",
         "Poziom U = difficulty 5. Regula twarda: grupy `must_have` NIE moga trafiac w prompt.",
         '"""',
         "",
         "U1 = ["]
for t in U1:
    linie.append("    (")
    for pole in t:
        linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
    linie.append("    ),")
linie.append("]")
src = "\n".join(linie) + "\n"
compile(src, "w2.py", "exec")
open(f"{D}/w2.py", "w", encoding="utf-8").write(src)
print("zapisano w2.py:", len(src), "znakow")
