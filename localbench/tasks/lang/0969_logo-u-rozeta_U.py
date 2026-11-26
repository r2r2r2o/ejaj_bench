"""logo-u-rozeta — Logo: rozeta z obróconych figur

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-u-rozeta", domain="logo", difficulty=5,
             title="Logo: rozeta z obróconych figur",
             prompt=(
                 "Narysuj rozetę z dwunastoma ramionami: każde ramię to figura foremna o trzech "
                 "bokach, a po jej narysowaniu żółw odsuwa się od punktu centralnego i skręca tak, by "
                 "kolejne ramię wypadło obok. Zwróć kod w ```logo."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["repeat 12", "12 ["],
                 ["rt 30", "360 / 12"],
                 ["trójkąt", "repeat 3"],
                 ["pu fd", "pd fd", "pu fd 60", "pd", "penup", "pendown", "pióro do góry", "pioro do gory"],
                 ["środk", "wokół"],
                 ["obrót", "kąt"],
             ]),
             solution=(
                 "repeat 12 [\n"
                 "  repeat 3 [fd 40 rt 120]\n"
                 "  pu fd 60 pd\n"
                 "  rt 30\n"
                 "]\n\n"
                 "; 12 ramion, skręt 360 / 12 = 30 stopni po każdej figurze.\n"
                 "; Wzór obraca się WOKÓŁ ŚRODKA, bo po narysowaniu trójkąta żółw odsuwa się od\n"
                 "; punktu centralnego, a potem obraca o kąt 30 i rysuje kolejny."
             ),
             expect="repeat 12, wewnętrzny trójkąt, skręt 30 stopni.")
]


def fill() -> None:
    register(_T)
