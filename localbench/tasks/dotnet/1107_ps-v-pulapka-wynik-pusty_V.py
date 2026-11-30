# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-v-pulapka-wynik-pusty
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""ps-v-pulapka-wynik-pusty — PowerShell: warunek przechodzi, choć wynik jest pusty

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-pulapka-wynik-pusty", domain="powershell", level=5,
             tags=["statyczna"],
             title="PowerShell: warunek przechodzi, choć wynik jest pusty",
             prompt=(
                 "Test oparty na wyniku polecenia zachowuje się nieprzewidywalnie: raz przechodzi, "
                 "raz nie, zależnie od tego, ile wyników wróciło. Wyjaśnij reguły rządzące takim "
                 "testem i podaj sposób weryfikacji odporny na domysły."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pust", "brak", "zero element", "false"],
                 ["fałsz", "falsz", "prawda", "konwersj", "rzutowan", "traktowan"],
                 ["osobno", "oddzieln", "jawn", "sprawdź", "sprawdz", "porównaj", "warunek"],
                 ["kolekcj", "tablic", "jeden element", "rozpakow", "elementów", "elementow"],
             ]),
             solution=(
                 "Puste wartości są w warunkach rzutowane na FAŁSZ: brak wyniku, pusta kolekcja, "
                 "pusty tekst i zero. Ale UWAGA: pusta kolekcja jest fałszem, a kolekcja z JEDNYM "
                 "elementem bywa ROZPAKOWANA do tej wartości — więc jej prawdziwość zależy od "
                 "samego elementu, a nie od tego, że coś zwrócono. Stąd sprzeczne objawy: raz "
                 "warunek „jeśli wynik” przechodzi przy braku danych w innym miejscu niż "
                 "oczekiwano. Poprawnie: sprawdzać jawnie, czy wynik jest BRAKIEM, czy jest "
                 "KOLEKCJĄ, i liczyć ELEMENTY; nie polegać na ogólnej prawdziwości. W pętlach "
                 "osobno obsłużyć pusty wynik, bo zero iteracji to nie to samo co brak danych do "
                 "przetworzenia — komunikat i kod wyjścia powinny to rozróżniać."
             ),
             expect="Puste wartości rzutują na fałsz, a jeden element bywa rozpakowany; sprawdzać brak i liczbę elementów jawnie.")
]


def fill() -> None:
    register(_T)
