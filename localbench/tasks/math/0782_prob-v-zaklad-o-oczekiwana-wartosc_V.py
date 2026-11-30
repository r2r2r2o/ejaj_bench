# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-v-zaklad-o-oczekiwana-wartosc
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prob-v-zaklad-o-oczekiwana-wartosc — Probabilistyka: gra o nieskończonej wartości oczekiwanej (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prob-v-zaklad-o-oczekiwana-wartosc", domain="probabilistyka", level=5,
             tags=["edge"],
             title="Probabilistyka: gra o nieskończonej wartości oczekiwanej (V)",
             prompt=(
                 "W grze rzucasz monetą do pierwszego orła; jeśli wypadnie w n-tym rzucie, "
                 "wygrywasz 2^n złotych. Wartość oczekiwana jest nieskończona, a mimo to nikt nie "
                 "zapłaci za tę grę dużo. Wyjaśnij tę sprzeczność i wskaż, co ją rozwiązuje."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["nieskończon", "nieskonczon", "rozbieżn", "rozbiezn", "suma", "szereg"],
                 ["użyteczn", "uzyteczn", "logarytm", "log", "malejac", "malejąc", "awersj", "awersja", "ryzyk"],
                 ["bankrut", "wypłacaln", "wyplacaln", "bank", "nie wypłaci", "nie wyplaci", "kapitał", "kapital", "limit"],
                 ["petersbursk", "petersburg", "paradoks"],
                 ["iteracj", "skończon", "skonczon", "praktyczn", "praktyczn", "ogrnicz", "limitowan", "maksymaln"],
             ]),
             solution=(
                 "Wartość oczekiwana jest NIESKOŃCZONA, bo SZEREG jest ROZBIEŻNY: składnik "
                 "`2^n · (1/2)^n` jest stały i równy 1, a takich składników jest nieskończenie "
                 "wiele. Sprzeczność rozwiązują trzy rzeczy naraz. (1) UŻYTECZNOŚĆ pieniędzy nie "
                 "jest liniowa — Bernoulli rozwiązał to LOGARYTMEM, przy którego funkcji "
                 "użyteczności szereg jest zbieżny; ludzie mają AWERSJĘ DO RYZYKA, więc liczą "
                 "użyteczność, a nie nominał. (2) WYPŁACALNOŚĆ: nikt nie WYPŁACI 2^n złotych dla "
                 "dużego n — BANKRUT kasyna albo brak KAPITAŁU ucina ogon, a wraz z nim "
                 "nieskończoność. (3) Liczba ITERACJI jest SKOŃCZONA w praktyce, więc ogon "
                 "rozkładu ma zerową masę. To PARADOKS PITERSBURSKI (św. Petersburg). Odpowiedź "
                 "nie brzmi „teoria jest zła”, ale „wartość oczekiwana nominału nie jest jedyną "
                 "miarą, a ogon rozkładu musi być osiągalny”."
             ),
             expect="Szereg rozbieżny (składniki równe 1); logarytmiczna użyteczność/awersja do "
                    "ryzyka, wypłacalność banku, skończona liczba iteracji. Paradoks petersburski.")
]


def fill() -> None:
    register(_T)
