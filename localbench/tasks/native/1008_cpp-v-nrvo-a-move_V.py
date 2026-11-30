# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-v-nrvo-a-move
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""cpp-v-nrvo-a-move — C++: std::move blokuje optymalizację zwrotu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-v-nrvo-a-move', domain='cpp',
             level=5,
             tags=[],
             title='C++: std::move blokuje optymalizację zwrotu (V)',
             prompt='Funkcja zwraca duży obiekt; po dopisaniu std::move w instrukcji return program zwolnił zamiast przyspieszyć. Dlaczego?',
             max_tokens=950,
             evaluator=must_have([
                 ['nrvo', 'rvo', 'elizj', 'elision', 'optymalizacj zwrotu', 'optymalizacja zwrotu'],
                 ['przeniesienie', 'przenoszen', 'rvalue'],
                 ['kopia', 'kopiow', 'kopiowan'],
                 ['lokalnej zmiennej', 'return obj', 'bez move'],
             ]),
             solution='Kompilator stosuje ELIZJĘ (RVO/NRVO): obiekt wynikowy jest budowany bezpośrednio w miejscu docelowym, bez kopii i bez przenoszenia. Gdy w instrukcji RETURN napiszesz std::move(obj), zamieniasz nazwę zmiennej na wyrażenie rvalue — a elizja wymaga właśnie nazwy, więc optymalizacja przestaje być możliwa i zamiast zera operacji powstaje PRZENIESIENIE, a przy typie bez przenoszenia — KOPIA. To jedna z niewielu sytuacji, w których std::move szkodzi. Reguła: przy zwracaniu lokalnej zmiennej pisz `return obj;`, bez move. std::move ma sens, gdy naprawdę chcesz oddać zasób z obiektu, który dalej istnieje.',
             expect="""Kompilator stosuje ELIZJĘ (RVO/NRVO): obiekt wynikowy jest budowany bezpośrednio w miejscu docelowym, bez kopii i bez przenoszenia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kopia, kopiow, kopiowan, lokalnej zmiennej, return obj, bez move.""")
]


def fill() -> None:
    register(_T)
