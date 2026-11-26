"""msbuild-v-rownolegle-budowanie — MSBuild: równoległe budowanie daje losowe błędy plików

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-rownolegle-budowanie", domain="msbuild", difficulty=4,
             tags=["statyczna"],
             title="MSBuild: równoległe budowanie daje losowe błędy plików",
             prompt=(
                 "Po włączeniu budowania jednoczesnego projekty czasem nie widzą plików "
                 "utworzonych przez innych, a błędy pojawiają się losowo. Wyjaśnij przyczynę "
                 "i jak opisać powiązania między projektami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["równoległ", "rownolegl", "parallel", "wielu naraz", "w tym samym czasie", "wąt"],
                 ["zależnośc", "zaleznos", "kolejnośc", "kolejnosc", "dependency", "kolejkowan"],
                 ["generowan", "wygener", "wyjści", "wyjsci", "artefakt", "wyjście", "wyjscie"],
                 ["deklaracj", "jawn", "projectreference", "referencj", "wskaz", "zbuduj najpierw", "przed"],
             ]),
             solution=(
                 "Budowanie RÓWNOLEGŁE uruchamia projekty jednocześnie, więc jeśli jeden "
                 "potrzebuje WYJŚCIA drugiego, a ZALEŻNOŚĆ nie jest zadeklarowana, wynik zależy "
                 "od tego, który zdąży — stąd LOSOWE błędy. Kolejność musi być JAWNA: "
                 "deklaracja referencji projektu powoduje, że zależność jest budowana NAJPIERW, "
                 "a jeśli plik jest GENEROWANY przez cel, trzeba dodatkowo opisać, że cel "
                 "zależy od tego wyjścia. Sprawdzenie: budowanie z jednym wątkiem ukrywa "
                 "problem, więc testować równolegle w CI — to wykrywa brakujące deklaracje. "
                 "Druga klasa problemów to współdzielone pliki pośrednie, które trzeba rozdzielić "
                 "per projekt."
             ),
             expect="Brak zadeklarowanej kolejności przy równoległości; jawne referencje projektu i zależność celu od wyjścia.")
]


def fill() -> None:
    register(_T)
