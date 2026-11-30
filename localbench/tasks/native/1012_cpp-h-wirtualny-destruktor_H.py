# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cpp-h-wirtualny-destruktor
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
"""cpp-h-wirtualny-destruktor — C++: brak wirtualnego destruktora (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cpp-h-wirtualny-destruktor', domain='cpp', level=4, tags=["edge"],
             title='C++: brak wirtualnego destruktora (H)',
             prompt='Klasa bazowa ma metodę wirtualną, ale destruktor nie-wirtualny. Obiekt klasy pochodnej usuwany przez wskaźnik bazy — co się dzieje?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyciek', 'nie wywoła', 'nie wywola', 'nie zostanie'],
                 ['destruktor bazowy', 'destruktor klasy pochodnej', '~b()',
                  # F0531: krótszy wariant
                  'destruktor pochodnej'],
                 ['wirtualnego destruktora', 'musi być wirtualny', 'musi byc wirtualny'],
                 ['undefined', 'niezdefiniowan', 'zachowanie'],
             ]),
             solution='Usunięcie obiektu pochodnego przez wskaźnik na bazę bez WIRTUALNEGO destruktora to ZACHOWANIE NIEZDEFINIOWANE (undefined): nie wolno zakładać, że destruktor klasy pochodnej wywoła się albo nie wywoła. Typowy efekt to brak wywołania destruktora pochodnej i wyciek jej zasobów (uchwyty plików, bufory, blokady), ale standard nie gwarantuje żadnego konkretnego wyniku ani przydziału pamięci. Reguła: klasa, po której ma się usuwać polimorficznie, potrzebuje wirtualnego destruktora (np. C++11 `virtual ~B() = default;`). `final` na pochodnej nie jest zamiennikiem wirtualnego destruktora bazy. Alternatywą jest chroniony destruktor nie-wirtualny w bazie, gdy `delete Base*` ma być zabronione. Podczas niszczenia bazy wirtualne wywołania są rozstrzygane jak dla bieżącej klasy w destrukcji; nie należy w destruktorze bazy polegać na implementacji z już niszczonego stanu pochodnej.',
             expect='Zachowanie niezdefiniowane (undefined): destruktor klasy pochodnej może nie wywołać się, więc jej zasoby mogą przeciekać; nie wolno zakładać konkretnego wyniku. Reguła: polimorficzna klasa bazowa potrzebuje wirtualnego destruktora albo chronionego nie-wirtualnego destruktora, gdy delete przez bazę jest zabronione; `final` nie zastępuje wirtualnego destruktora.')
]


def fill() -> None:
    register(_T)
