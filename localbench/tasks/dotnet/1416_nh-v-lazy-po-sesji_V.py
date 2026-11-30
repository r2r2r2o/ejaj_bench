# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-v-lazy-po-sesji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""nh-v-lazy-po-sesji — NHibernate: po zamknięciu sesji dane powiązane są niedostępne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-lazy-po-sesji", domain="nhibernate", level=5,
             tags=["statyczna"],
             title="NHibernate: po zamknięciu sesji dane powiązane są niedostępne",
             prompt=(
                 "Po zamknięciu sesji próba odczytu powiązanej kolekcji kończy się wyjątkiem. "
                 "Wyjaśnij, dlaczego obiekt nadal istnieje, a dane nie, i jak to rozwiązać "
                 "poprawnie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["laz", "leniw", "lazy", "odrocz", "proxy", "pełnomocnik", "pelnomocnik", "zaślepk", "zaslepk"],
                 ["sesj", "kontekst", "zamkni", "zamkniet", "rozłącz", "rozlacz", "poza"],
                 ["zaciąg", "zaciag", "fetch", "eager", "przed zamknięciem", "przed zamknieciem", "wczytaj"],
                 ["projekcj", "dto", "model widoku", "model odczytu", "tylko potrzebn", "tylko potrzebne"],
             ]),
             solution=(
                 "Obiekt w pamięci to PEŁNOMOCNIK (proxy) zamiast prawdziwej kolekcji: zna "
                 "identyfikator i czeka na SESJĘ, żeby dociągnąć dane. Po ZAMKNIĘCIU sesji nie "
                 "ma już kontekstu, więc odczyt kończy się WYJĄTKIEM — obiekt istnieje, dane nie. "
                 "Rozwiązania, w kolejności jakości: (1) PROJEKCJA na model odczytu z tylko "
                 "potrzebnymi polami — najlepsze, bo nie zależy od leniwego ładowania i nie "
                 "ciągnie grafów; (2) ZACIĄGNIĘCIE powiązań PRZED zamknięciem sesji (fetch); "
                 "(3) wydłużenie zakresu sesji do całego żądania, ale to tylko odsuwa problem i "
                 "grozi leniwym ładowaniem w warstwie widoku. Nie należy „naprawiać” przez "
                 "wyłączanie leniwości globalnie, bo to zamienia problem w wydajnościowy."
             ),
             expect="Pełnomocnik czeka na sesję; projekcja na model odczytu albo zaciągnięcie przed zamknięciem.")
]


def fill() -> None:
    register(_T)
