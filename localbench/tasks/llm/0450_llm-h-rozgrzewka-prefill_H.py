# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-h-rozgrzewka-prefill
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-h-rozgrzewka-prefill — Prefill, dekodowanie i wąskie gardło pamięci

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-h-rozgrzewka-prefill", domain="llm", level=4, tags=["edge", "statyczna"],
             title="Prefill, dekodowanie i wąskie gardło pamięci",
             prompt=(
                 "Zapytanie ma 4000 tokenów wejścia i 500 tokenów wyjścia. Wyjaśnij, dlaczego czas "
                 "odpowiedzi nie rośnie liniowo z długością wejścia tak samo jak z długością wyjścia, "
                 "i wskaż, co ogranicza przepustowość na karcie z małą pamięcią."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["prefill", "faza wstępn", "przetwarzanie promptu"],
                 ["równolegl", "równoległ", "parallel", "jednym przebiegu"],
                 ["dekodowan", "generacj", "token po tokenie", "autoregres"],
                 ["przepustowosc pamieci", "memory bandwidth", "waskim gardlem"],
                 ["kv cache", "pamięć cache", "rozmiar batcha", "batch"],
             ]),
             solution=(
                 "Wejście liczy się w fazie PREFILL: wszystkie 4000 tokenów przetwarzane są "
                 "RÓWNOLEGLE w jednym przebiegu macierzowym, więc koszt jest duży, ale liczony raz. "
                 "Wyjście powstaje w DEKODOWANIU: 500 osobnych kroków, każdy zależny od "
                 "poprzedniego, więc czas rośnie liniowo z liczbą tokenów i to jest wolniejsza faza. "
                 "Przy małej pamięci wąskim gardłem jest PRZEPUSTOWOŚĆ PAMIĘCI — każdy krok musi "
                 "wczytać wagi i KV CACHE, a nie moc obliczeniowa. Dlatego większy batch podnosi "
                 "wykorzystanie karty, dopóki pamięć pozwala."
             ),
             expect="""Prefill równoległy vs dekodowanie sekwencyjne; wąskie gardło = bandwidth.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przepustowosc pamieci, memory bandwidth, waskim gardlem, kv cache, pamięć cache, rozmiar batcha, batch.""")
]


def fill() -> None:
    register(_T)
