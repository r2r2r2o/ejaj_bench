"""instr-u-format-liczbowy — Instrukcje: format liczbowy i zaokrąglanie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="instr-u-format-liczbowy", domain="instrukcje", difficulty=5, tags=["statyczna"],
             title="Instrukcje: format liczbowy i zaokrąglanie (ultra hard)",
             prompt=(
                 "Polecenie: „podaj wynik 10/3 z dokładnością do dwóch miejsc po przecinku, "
                 "z przecinkiem jako separatorem i bez spacji”. Wykonaj i omów pułapki."
             ),
             max_tokens=700,
             evaluator=reject_specific_claim(must_have([
                 ['trzy i trzydziesci trzy setne', '3,33', 'trzydzieści trzy setne', 'trzydziesci trzy setne'],
                 ['trzecie miejsce', 'trzecia cyfra', 'zaokraglenie w dol', 'zaokrąglenie w dół'],
                 ['przecinek', 'konwencja polska', 'separator dziesietny'],
                 ['okresow', 'nieskonczon', '0,3333', 'ulamek dziesietny'],
                 ['bez spacji', 'spacja przy tysiacach', 'nie wstawiac spacji'],
             ]), [r'zapis 3,3 jest bledem.{0,15}trzeba dopisac zero']),
             solution=(
                 "10/3 to 3,3333… (ułamek dziesiętny okresowy); trzecie miejsce to 3, "
                 "więc po zaokrągleniu do dwóch miejsc wynik to 3,33. Separator to przecinek; "
                 "zapis jest bez spacji. Zapis 3,3 ma tylko jedno miejsce; trzeba wrócić "
                 "do obliczenia i zaokrąglić do 3,33, a nie dopisywać zero, gdyż 3,30 "
                 "jest inną wartością niż właściwy wynik."
             ),
             expect="3,33 — przecinek, dwa miejsca, bez spacji; zaokrąglenie patrzy na trzecią cyfrę.")
]


def fill() -> None:
    register(_T)
