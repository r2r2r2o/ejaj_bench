# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-v-selekcja-cech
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
"""ml-v-selekcja-cech — ML: model z setką cech działa gorzej niż z dwudziestoma

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-v-selekcja-cech", domain="ml", level=5,
             tags=["statyczna"],
             title="ML: model z setką cech działa gorzej niż z dwudziestoma",
             prompt=(
                 "Po dodaniu kolejnych zmiennych jakość modelu spadła, a na treningu nadal rośnie. "
                 "Wyjaśnij mechanizm i jak wybierać cechy w sposób powtarzalny."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nadmiern", "przeuczen", "przeucz", "overfit", "zapamiętyw", "zapamiet", "szum"],
                 ["walidacj", "walidacyjn", "testow", "odłożon", "odlozon", "niezależn", "niezalezn"],
                 ["selekcj", "wybór", "wybor", "redukcj", "współliniow", "wspolliniow", "korelacj"],
                 ["przycinan", "regularyzacj", "kary", "ogranicz", "liczba cech", "prostsz"],
             ]),
             solution=(
                 "To NADMIERNE DOPASOWANIE: zbyt wiele cech pozwala modelowi dopasować SZUM w "
                 "danych uczących, więc wynik na treningu rośnie, a na nowych danych spada. "
                 "Dodatkowo WSPÓŁLINIOWOŚĆ rozmywa wkład cech i utrudnia interpretację. "
                 "Powtarzalna selekcja: (1) oceniać na zbiorze WALIDACYJNYM/TESTOWYM "
                 "NIEZALEŻNYM od uczącego, nigdy na treningowym; (2) odsiać cechy na podstawie "
                 "wiedzy o procesie (niedostępne, przeciekowe, duplikaty); (3) usunąć silnie "
                 "skorelowane; (4) zastosować selekcję lub REGULARYZACJĘ z karą za liczbę "
                 "parametrów, a wynik potwierdzić powtórzoną walidacją krzyżową. Liczba cech ma "
                 "wynikać z pomiaru, nie z ambicji."
             ),
             expect="Nadmierne dopasowanie do szumu; ocena na niezależnym zbiorze, usuwanie współliniowych, regularyzacja.")
]


def fill() -> None:
    register(_T)
