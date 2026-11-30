# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csharp-h-inicjalizator-a-konstruktor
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
"""csharp-h-inicjalizator-a-konstruktor — C#: inicjalizator właściwości a konstruktor (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='csharp-h-inicjalizator-a-konstruktor', domain='csharp', level=4, tags=["edge"],
             title='C#: inicjalizator właściwości a konstruktor (H)',
             prompt='Klasa ma właściwość public int X { get; } = 5; a konstruktor bezparametrowy przypisuje X = 10. Co zwróci new K().X i w jakiej kolejności wykonywane są te przypisania?',
             max_tokens=900,
             evaluator=must_have([
                 ['zwróci 10', 'zwroci 10', 'wynik to 10', 'odpowie 10'],
                 ['najpierw', 'przed konstruktor', 'pierwsze'],
                 ['potem', 'nadpis', 'nadpisuje', 'przesłania'],
                 ['tylko w konstruktorze', 'tylko przez', 'nie można zmienić', 'nie mozna zmienic'],
             ]),
             solution='Zwróci 10. Kolejność wykonania: NAJPIERW działają inicjalizatory pól i właściwości (w kolejności deklaracji w klasie), POTEM ciało konstruktora — więc przypisanie w konstruktorze NADPISUJE wartość z inicjalizatora. Warto wiedzieć, że inicjalizator wykonuje się PRZED wywołaniem konstruktora bazowego, a pola readonly można ustawiać TYLKO W KONSTRUKTORZE (albo w inicjalizatorze), więc właściwość tylko do odczytu z wartością 5 i przypisaniem w konstruktorze jest legalna. Pułapka: w klasach z wieloma konstruktorami łańcuch „: this(...)” powoduje, że inicjalizatory wykonują się RAZ, a nie raz na każdy konstruktor.',
             expect="""10 — inicjalizatory działają najpierw, potem ciało konstruktora nadpisuje wartość.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zwróci 10, zwroci 10, wynik to 10, odpowie 10, tylko w konstruktorze, tylko przez, nie można zmienić, nie mozna zmienic.""")
]


def fill() -> None:
    register(_T)
