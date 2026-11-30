# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-h-limit-a-strumien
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""kod-h-limit-a-strumien — Kod: limit a strumień danych (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-h-limit-a-strumien', domain='kod', level=4, tags=["edge"],
             title='Kod: limit a strumień danych (H)',
             prompt='Funkcja czytająca strumień robi pętlę while (linia = czytaj()) bez limitu i pamięć rośnie. Co jest przyczyną i jak zbudować bezpieczne przetwarzanie?',
             max_tokens=900,
             evaluator=must_have([
                 ['przyrostowo', 'wyników pośrednich', 'wynikow posrednich', 'nieskończonym'],
                 ['bufor', 'calosc', 'całego pliku', 'cały plik', 'w pamieci', 'w pamięci'],
                 ['strumieniowe', 'linia po linii', 'kawałek po kawałku', 'kawalek po kawalku'],
                 ['backpressure', 'presja', 'wolniejszy konsument', 'ogranicz predkosc', 'ogranicz prędkość'],
             ]),
             solution='Czytanie „wszystkiego naraz” trzyma w PAMIĘCI CAŁY plik (albo cały strumień w buforach), więc przy dużych danych pamięć rośnie bez ograniczeń — a przy źródle nieskończonym (log, socket) proces nigdy się nie kończy. Poprawnie: przetwarzaj PRZYROSTOWO (linia po linii, KAWAŁEK po kawałku) i nie gromadź wyników pośrednich. Do tego BACKPRESSURE: jeśli konsument jest wolniejszy od producenta, trzeba zwolnić czytanie (albo ograniczyć kolejkę), a nie buforować w nieskończoność — inaczej pamięć rośnie mimo „streamingu”. Elementy: limit rozmiaru rekordu (żeby jedna ogromna linia nie wywróciła procesu), limit czasu, obsługa zerwanego połączenia i zamykanie w finally/using. Reguła ogólna: NIGDY nie zakładaj, że dane zmieszczą się w pamięci — przetwarzanie strumieniowe jest domyślne, nie opcjonalne.',
             expect="""Brak limitu i buforowanie całości: pamięć rośnie, źródło nieskończone nigdy się nie kończy. Przetwarzaj przyrostowo, dodaj backpressure, limity rekordu i czasu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: strumieniowe, linia po linii, kawałek po kawałku, kawalek po kawalku.""")
]


def fill() -> None:
    register(_T)
