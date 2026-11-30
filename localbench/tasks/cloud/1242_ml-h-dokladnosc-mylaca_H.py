# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-h-dokladnosc-mylaca
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""ml-h-dokladnosc-mylaca — ML: model ma wysoki wskaźnik trafności i jest bezużyteczny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-h-dokladnosc-mylaca", domain="ml", level=4,
             tags=["edge", "statyczna"],
             title="ML: model ma wysoki wskaźnik trafności i jest bezużyteczny",
             prompt=(
                 "Model rozpoznający rzadkie zdarzenie ma bardzo wysoki wskaźnik poprawnych "
                 "odpowiedzi, a w praktyce nie wykrywa niczego. Wyjaśnij, jak to możliwe, i "
                 "jaką metrykę podać zamiast niego."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["niezbalansowan", "niezbilansowan", "rzadk", "mniejszośc", "mniejszosc", "dominuj", "większośc", "wiekszosc"],
                 ["zawsze", "wszystko", "jedna klasa", "najczęstsz", "najczestsz", "stała odpowiedz", "stala odpowiedz"],
                 ["czułośc", "czulosc", "recall", "precyzj", "precision", "f1"],
                 ["macierz", "confusion", "pomyłek", "pomylek", "fałszyw", "falszyw", "trafien"],
             ]),
             solution=(
                 "Wskaźnik poprawnych odpowiedzi liczy wszystkie przypadki, a przy danych "
                 "NIEZBALANSOWANYCH klasa DOMINUJĄCA stanowi niemal całość zbioru. Model, który "
                 "ZAWSZE mówi „brak zdarzenia”, ma więc wysoki wskaźnik i zerową użyteczność — "
                 "rzadkiej klasy nie wykrywa nigdy. Trzeba patrzeć na metryki per klasa: "
                 "CZUŁOŚĆ (ile z rzeczywistych zdarzeń złapano), PRECYZJĘ (ile alarmów było "
                 "prawdziwych) i ich wypadkową; pełny obraz daje MACIERZ POMYŁEK z liczbą FAŁSZYWYCH "
                 "przeczeń i fałszywych alarmów. Wybór metryki zależy od kosztu obu błędów, nie "
                 "od tego, która wygląda lepiej."
             ),
             expect="""Klasa dominująca daje wysoki wskaźnik przy zerowej czułości; czułość, precyzja i macierz pomyłek.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zawsze, wszystko, jedna klasa, najczęstsz, najczestsz, stała odpowiedz, stala odpowiedz.""")
]


def fill() -> None:
    register(_T)
