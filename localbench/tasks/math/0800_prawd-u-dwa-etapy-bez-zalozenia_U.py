# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prawd-u-dwa-etapy-bez-zalozenia
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""prawd-u-dwa-etapy-bez-zalozenia — Prawdopodobieństwo: dwa etapy bez niezależności (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prawd-u-dwa-etapy-bez-zalozenia', domain='prawdopodobienstwo',
             level=6,
             tags=[],
             title='Prawdopodobieństwo: dwa etapy bez niezależności (U)',
             prompt='Dwie maszyny wykonują kolejne etapy tego samego zadania. Pierwsza psuje 10% sztuk, druga 5% — ale druga psuje tylko te, które przeszły całą. Czy odsetek braków to 15%, i jak to policzyć prawidłowo?',
             max_tokens=1100,
             evaluator=must_have([
                 ['0,145', '14,5', '14.5', '0.145'],
                 ['0,855', '0.855'],
                 ['iloczyn', 'mnoż', 'mnoz', 'prawdopodobieństw', 'prawdopodobienstw'],
                 ['prawdopodobieństwo warunkowe', 'prawdopodobienstwo warunkowe', 'warunkowe', 'warunk'],
             ]),
             solution='Nie wolno SUMOWAĆ odsetek, bo druga maszyna psuje tylko sztuki, które przeszły pierwszą. Liczba dobra po pierwszej to 0,9, po drugiej 0,9 · 0,95 = 0,855, więc braki to 1 - 0,855 = 0,145, czyli 14,5%. Suma 10% + 5% dałaby 15% i jest błędna, bo liczy Drugą wadę także na sztukach już odrzuconych. Formalnie: P(brak) = 1 - P(dobra1)·P(dobra2 | dobra1), a nie P(brak1) + P(brak2). Jeśli etapy są NIEZALEŻNE w sensie wad, iloczyn prawdopodobieństw dobra jest poprawny; jeśli nie (np. ta sama wada przenosi się dalej), trzeba podać prawdopodobieństwo WARUNKOWE z danych. Różnica 0,5 punktu procentowego rośnie, gdy wad jest więcej — przy 30% i 20% suma daje 50%, a poprawny wynik to 44%.', expect="""Nie wolno SUMOWAĆ odsetek, bo druga maszyna psuje tylko sztuki, które przeszły pierwszą. Liczba dobra po pierwszej to 0,9, po drugiej 0,9 · 0,95 = 0,855, więc braki to 1 - 0,855 = 0,145, czyli 14,5%. Suma 10% + 5% dałaby 15% i jest błędna, bo liczy Drugą wadę także na sztukach już odrzuconych. Formalnie: P(brak) = 1 - P(dobra1)·P(dobra2 | dobra1), a nie P(brak1) + P(brak2). Jeśli etapy są NIEZALEŻNE w sensie wad, iloczyn prawdopodobieństw dobra jest poprawny; jeśli nie (np. ta sama wada przenosi się dalej), trzeba podać prawdopodobieństwo WARUNKOWE z danych. Różnica 0,5 punktu procentowego rośnie, gdy wad jest więcej — przy 30% i 20% suma daje 50%, a poprawny wynik to 44%.""")
]


def fill() -> None:
    register(_T)
