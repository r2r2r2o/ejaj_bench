# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-v-kontrapozycja-w-regulaminie
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wniosk-v-kontrapozycja-w-regulaminie — Wnioskowanie: co wynika z „jeśli…, to…” w regulaminie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="wniosk-v-kontrapozycja-w-regulaminie", domain="wnioskowanie",
             level=5,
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
             expect="""Kontrapozycja daje rozpatrzony → w terminie; ścisła reguła wyklucza wyjątek, ale nie gwarantuje rozpatrzenia wniosku terminowego.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: uprawnion, poprawn, kolega ma rację, kolega ma racje.""")
]


def fill() -> None:
    register(_T)
