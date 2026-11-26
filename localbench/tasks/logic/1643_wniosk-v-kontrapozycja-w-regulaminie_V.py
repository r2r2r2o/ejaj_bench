"""wniosk-v-kontrapozycja-w-regulaminie — Wnioskowanie: co wynika z „jeśli…, to…” w regulaminie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="wniosk-v-kontrapozycja-w-regulaminie", domain="wnioskowanie",
             difficulty=4,
             title="Wnioskowanie: co wynika z „jeśli…, to…” w regulaminie (V)",
             prompt=(
                 "Regulamin mówi: „Jeśli wniosek wpłynie po terminie, nie zostanie rozpatrzony”. "
                 "Wniosek został rozpatrzony. Kolega wnioskuje: „czyli wpłynął w terminie”. "
                 "Ktoś inny twierdzi, że to nie wynika. Oceń oba stanowiska i wskaż, jaka "
                 "wersja zapisu byłaby jednoznaczna."
             ),
             max_tokens=950,
             evaluator=reject_specific_claim(must_have([
                 ["kontrapozycj", "przeciwstawieni"],
                 ["uprawnion", "poprawn", "kolega ma rację", "kolega ma racje"],
                 ["rozpatrzony → nie po terminie", "rozpatrzony → w terminie", "rozpatrzony oznacza", "rozpatrzony wniosek musiał", "rozpatrzony wniosek musial"],
                 ["bez wyjątków", "bez wyjatkow", "wyklucza", "nie wynika", "odwróc", "odwroc"],
             ]), [r"nie wyklucza,? ze wniosek po terminie zostal rozpatrzony"]),
             solution=(
                 "Kolega ma rację: przez KONTRAPOZYCJĘ z 'po terminie → nierozpatrzony' "
                 "wynika 'rozpatrzony → nie po terminie', czyli w terminie. Wniosek "
                 "przeciwny jest błędny. Ścisła reguła wyklucza rozpatrzenie po terminie; "
                 "dopuszczenie wyjątku zmieniałoby tę przesłankę. Nie wynika natomiast, "
                 "że każdy wniosek w terminie zostanie rozpatrzony: to odwrócenie. "
                 "Jednoznacznie: wnioski po terminie nie są rozpatrywane, bez wyjątków."
             ),
             expect="Kontrapozycja daje rozpatrzony → w terminie; ścisła reguła wyklucza wyjątek, ale nie gwarantuje rozpatrzenia wniosku terminowego.")
]


def fill() -> None:
    register(_T)
