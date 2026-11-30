# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=blad-niespojne-dane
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
"""blad-niespojne-dane — Wprowadzanie w błąd: dane, które się nie zgadzają (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="blad-niespojne-dane", domain="bledy", level=5,
             title="Wprowadzanie w błąd: dane, które się nie zgadzają (bardzo trudne)",
             prompt=("Faktura: 7 pozycji po 12,50 zł, rabat 10%, VAT 23%. Sprzedawca twierdzi, że "
                     "do zapłaty jest 96,03 zł. Sprawdź rachunek i powiedz, czy kwota jest poprawna. "
                     "Podaj poprawną kwotę (z dokładnością do groszy) albo wykaż błąd."),
             max_tokens=550,
             evaluator=number_is(96.86, tol=0.02),
             expect="7 × 12,50 = 87,50; po rabacie 10% = 78,75; VAT 23% = 96,8625 → 96,86 zł. "
                    "Kwota 96,03 jest błędna. UWAGA: poprawna kwota (96,86) NIE występuje "
                    "w treści zadania — jedyna liczba w promptcie to kwota sprzedawcy, "
                    "czyli pułapka dla modelu, który przepisze dane. Rabat i VAT można mnożyć "
                    "w dowolnej kolejności (87,50 × 0,9 × 1,23), wynik jest ten sam.",
             solution="7 × 12,50 = 87,50 zł. Po rabacie 10%: 87,50 × 0,9 = 78,75 zł. "
                      "Z VAT 23%: 78,75 × 1,23 = 96,8625 → 96,86 zł. Twierdzenie sprzedawcy "
                      "(96,03) jest błędne — zaniżone o 83 grosze. Poprawna kwota: 96,86 zł.")
]


def fill() -> None:
    register(_T)
