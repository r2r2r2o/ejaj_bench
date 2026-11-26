"""xml-u-rekonstrukcja-dokumentu — XML: odtworzenie dokumentu z listy ścieżek (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-rekonstrukcja-dokumentu", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: odtworzenie dokumentu z listy ścieżek (ultra hard)",
             prompt=(
                 "Masz listę ścieżek XPath do liści: `/a/b/c`, `/a/b/d`, `/a/e/f`. Odtwórz "
                 "strukturę dokumentu i opisz algorytm, który zrobi to dla dowolnej listy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["wspóln", "wspoln", "prefiks", "common prefix", "najdłuższ"],
                 ["drzew", "tree", "węzł", "wezlow", "node"],
                 ["korzeń", "korzen", "root", "pierwsz"],
                 ["powtarz", "istnieje", "już jest", "juz jest", "nie duplikuj", "scalaj"],
                 ["dzieci", "potomk", "syn", "child", "dziecko"],
                 ["<a>", "a>", "element"],
             ]),
             solution=(
                 "Wynik: `<a><b><c/><d/></b><e><f/></e></a>`. Algorytm: dla każdej ścieżki idź od "
                 "KORZENIA i dla każdego segmentu sprawdzaj, czy dziecko o tej nazwie już ISTNIEJE "
                 "— jeśli tak, nie duplikuj (schodź w nie), jeśli nie, utwórz. Wspólne prefiksy "
                 "ścieżek zlewają się w jedno poddrzewo. Kluczowe: drzewo buduje się przyrostowo, "
                 "z węzłami scalanymi po nazwie, a liście (te bez dalszych segmentów) stają się "
                 "pustymi elementami."
             ),
             expect="<a><b><c/><d/></b><e><f/></e></a>; segmant po segmencie, bez duplikatów.")
]


def fill() -> None:
    register(_T)
