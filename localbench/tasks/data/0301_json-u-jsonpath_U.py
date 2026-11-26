"""json-u-jsonpath — JSON: JSONPath i pułapki rekurencji (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="json-u-jsonpath", domain="json", difficulty=5, tags=["statyczna"],
             title="JSON: JSONPath i pułapki rekurencji (ultra hard)",
             prompt=(
                 "Dokument: `{\"a\": {\"b\": [{\"c\": 1}, {\"c\": 2}]}, \"d\": [{\"c\": 3}]}`\n"
                 "a) Co zwróci `$..c`?\n"
                 "b) Czym `$..c` różni się od `$.a.b[*].c`?\n"
                 "c) Co zwróci `$..*` i dlaczego jest kosztowne?\n"
                 "d) Dlaczego różne biblioteki zachowują się inaczej przy tej samej ścieżce?"
             ),
             max_tokens=750,
             # F0479: RFC 9535 STANDARYZUJE JSONPath (2024); różnice zostały
             # w starszych silnikach. `$..*` wybiera potomków, nie root.
             evaluator=reject_specific_claim(must_have([
                 ["1", "2", "3"],
                 ["rekuren", "descendant", "dowolnym poziomie", "głębokoś", "glebokos"],
                 ["każdy węzeł", "kazdy wezel", "wszystkie węzły", "wszystkie wezly",
                  "potom", "descendant"],
                 ["skan", "całe drzewo", "cale drzewo", "koszt", "wolniejsz"],
                 ["rfc 9535", "9535", "standard", "standaryzowan"],
                 ["implementacj", "różnic", "roznic", "dialekt", "starsz"],
             ]), ["brak standardu", "nie ma standardu", "nie jest standaryzowan",
                   "tylko propozycja", "jedynie propozycja"]),
             solution=(
                 'a) `$..c` zwraca WSZYSTKIE wartości kluczy `c` na dowolnym poziomie: '
                 '[1, 2, 3].\n'
                 'b) `$..c` to zstępujący (descendant) wybór rekurencyjny — szuka '
                 'w całym drzewie; `$.a.b[*].c` to ścieżka dokładna, tylko w `a.b`.\n'
                 'c) `$..*` zwraca każdego POTOMKA (wszystkie węzły poza korzeniem wejścia) — '
                 'wymaga przejścia całego drzewa (skan), więc jest kosztowne.\n'
                 'd) JSONPath STANDARYZUJE RFC 9535; różnice między bibliotekami biorą się '
                 'ze STARSZYCH implementacji i dialektów sprzed standardu.'
             ),
             expect="[1,2,3]; rekurencja vs ścieżka; $..* to potomkowie; RFC 9535.")
]


def fill() -> None:
    register(_T)
