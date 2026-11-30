# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-u-podzial-pracy-uczenie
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
"""ml-u-podzial-pracy-uczenie — ML: system uczy się na danych, których nie kontroluje

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-u-podzial-pracy-uczenie", domain="ml", level=6,
             tags=["statyczna"],
             title="ML: system uczy się na danych, których nie kontroluje",
             prompt=(
                 "Model ma być douczany na bieżąco danymi z produkcji. Opisz ryzyka takiego "
                 "podejścia i warunki, które muszą być spełnione, by to miało sens."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etykiet", "etykietowan", "oznaczen", "opisanie", "prawdziw", "ground truth", "opóźnion", "opoznion"],
                 ["jakośc", "jakosc", "zaszumion", "błędn", "bledn", "weryfikacj", "kontrol", "audyt"],
                 ["sprzężeni", "sprzezeni", "pętla", "petla", "feedback", "wzmacnia", "utrwal", "błęd", "bled"],
                 ["kandydat", "cień", "shadow", "test", "walidacj", "porównan", "porownan", "wersj", "wersjonowan"],
                 ["cofnięcie", "cofniecie", "rollback", "monitor", "zatrzyman", "wyłącznik", "wylacznik", "nadzór", "nadzor"],
             ]),
             solution=(
                 "Uczenie na danych produkcyjnych ma trzy zasadnicze ryzyka. (1) ETYKIETY: w "
                 "produkcji zwykle ich nie ma albo nadchodzą Z OPÓŹNIENIEM i są gorszej JAKOŚCI — "
                 "douczanie na błędnych etykietach psuje model. (2) PĘTLA SPRZĘŻENIA: model "
                 "wpływa na to, jakie dane powstają (pokazuje to, co przewidział), więc uczy się "
                 "na własnych decyzjach i UTRWALA błędy; trzeba dbać o eksplorację i dane z "
                 "innego źródła. (3) BRAK KONTROLI: zmiana danych może przejść niezauważona. "
                 "Warunki sensowności: osobny zbiór walidacyjny z WIARYGODNYMI etykietami; nowy "
                 "model przechodzi jako KANDYDAT (cień) obok działającego, porównywany na "
                 "wspólnym okresie; WDROŻENIE z możliwością COFNIĘCIA; MONITORING jakości po "
                 "wdrożeniu i WYŁĄCZNIK bezpieczeństwa; wersjonowanie danych i modeli, żeby dało "
                 "się odtworzyć każdy wynik. Bez tych elementów „uczenie online” to lot bez "
                 "przyrządów."
             ),
             expect="Etykiety opóźnione i zaszumione, pętla sprzężenia utrwalająca błędy; kandydat w cieniu, monitoring, cofnięcie.")
]


def fill() -> None:
    register(_T)
