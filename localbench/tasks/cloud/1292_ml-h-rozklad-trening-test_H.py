# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-h-rozklad-trening-test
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
"""ml-h-rozklad-trening-test — ML: przeciek przez normalizację (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ml-h-rozklad-trening-test', domain='ml', level=4, tags=["edge", "statyczna"],
             title='ML: przeciek przez normalizację (H)',
             prompt='Standaryzacja wykonana na CAŁYM zbiorze przed podziałem na trening i test daje na teście wyniki lepsze niż w produkcji. Jaki to błąd?',
             max_tokens=900,
             evaluator=must_have([
                 ['data leakage', 'przeciek informacji', 'wyciek informacji'],
                 ['zawierają informację z', 'zawieraja informacje z', 'zawyżony', 'zawyzony'],
                 ['na treningu', 'tylko na treningu', 'fit na treningu', 'treningow'],
                 ['statystyk', 'sredni', 'średni', 'odchylen'],
             ]),
             solution='To PRZECIEK INFORMACJI (data leakage): statystyki (średnia, odchylenie standardowe) policzone na CAŁYM ZBIORZE zawierają informację z części testowej, więc model „widział” coś, czego w produkcji nie zobaczy. Skutek: wynik na teście jest zawyżony, a na produkcji spada. Poprawnie: podziel dane NAJPIERW, a potem FIT transformacji TYLKO NA TRENINGU i tym samym obiektem przekształć test (w scikit-learn: Pipeline + fit_transform na treningu, transform na teście; walidacja krzyżowa wewnątrz treningu). Ta sama zasada dotyczy imputacji braków, selekcji cech, kodowania kategorii i ważenia klas. Reguła do zapamiętania: wszystko, co liczy STATYSTYKI z danych, jest częścią modelu i musi być dopasowane wyłącznie na treningu.',
             expect="""Przeciek: statystyki policzone na całym zbiorze przed podziałem. Transformacje dopasowuje się WYŁĄCZNIE na treningu, potem stosuje na teście (Pipeline).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: data leakage, przeciek informacji, wyciek informacji, zawierają informację z, zawieraja informacje z, zawyżony, zawyzony.""")
]


def fill() -> None:
    register(_T)
