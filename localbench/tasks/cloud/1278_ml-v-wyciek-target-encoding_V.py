# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-v-wyciek-target-encoding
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
"""ml-v-wyciek-target-encoding — ML: kodowanie kategorii z wyciekiem celu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ml-v-wyciek-target-encoding', domain='ml',
             level=5,
             tags=['statyczna'],
             title='ML: kodowanie kategorii z wyciekiem celu (V)',
             prompt='Model po zakodowaniu zmiennej kategorycznej średnią wartością celu ma świetne wyniki w walidacji i słabe na produkcji. Co przecieka i jak to zrobić poprawnie?',
             max_tokens=950,
             evaluator=must_have([
                 ['kodowanie średnią celu', 'widzi swoją własną wartość'],
                 ['całym zbiorze', 'calym zbiorze', 'razem z wierszem'],
                 ['out-of-fold', 'krzyżowej', 'krzyzowej'],
                 ['wygładzać', 'wygladzac', 'średniej globalnej', 'sredniej globalnej'],
             ]),
             solution='Kodowanie średnią celu jest WYCIEKIEM, gdy liczy się je na CAŁYM zbiorze razem z wierszem, który potem jest oceniany: wiersz „widzi” swoją własną wartość celu, więc model dostaje informację, której nie będzie miał na produkcji. Na produkcji kodowanie liczy się z danych historycznych bez bieżącej obserwacji, stąd spadek. Poprawnie: liczyć kodowanie OUT-OF-FOLD (w KRZYŻOWEJ walidacji, dla każdego folda z pozostałych), a średnią WYGŁADZAĆ ku średniej globalnej, żeby rzadkie kategorie nie były kodowane pojedynczymi obserwacjami. Przy podziale czasowym kodowanie musi używać tylko danych z przeszłości.',
             expect="""Kodowanie średnią celu jest WYCIEKIEM, gdy liczy się je na CAŁYM zbiorze razem z wierszem, który potem jest oceniany: wiersz „widzi” swoją własną wartość celu, więc model dostaje informację, której nie będzie miał na produkcji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: out-of-fold, krzyżowej, krzyzowej, wygładzać, wygladzac, średniej globalnej, sredniej globalnej.""")
]


def fill() -> None:
    register(_T)
