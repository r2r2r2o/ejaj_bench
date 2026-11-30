# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-v-wyciek-z-przyszlosci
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
"""ml-v-wyciek-z-przyszlosci — ML: model z AUC 0,99, który nie działa (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-v-wyciek-z-przyszlosci", domain="ml",
             level=5, tags=["statyczna"],
             title="ML: model z AUC 0,99, który nie działa (V)",
             prompt=(
                 "Model przewidujący odejście klientów osiąga AUC 0,99 na zbiorze testowym, a po "
                 "wdrożeniu nie odróżnia odejść od pozostania lepiej niż losowo. Dane zawierały "
                 "kolumnę „liczba dni od ostatniego logowania” oraz informację o zamknięciu "
                 "konta. Co poszło nie tak i jak to wykryć w przyszłości?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["wyciek", "przeciek", "leakage", "leak"],
                 ["przyszłoś", "przyszlosc", "przyszły", "przyszly", "po fakcie", "po zdarzeniu"],
                 ["dostępn", "dostepn", "w momencie predykcj", "w chwili predykcj", "przed odejściem",
                  "przed odejsciem", "w momencie decyzji"],
                 ["zamknięc", "zamkniec", "anulow", "status kont", "po odejściu", "po odejsciu"],
                 ["podział czasow", "podzial czasow", "chronologiczn", "chronolog", "out-of-time",
                  "po dacie", "po czasie"],
             ]),
             solution=(
                 "To WYCIEK informacji z PRZYSZŁOŚCI (leakage). Model dostał cechy, które "
                 "pojawiają się dopiero PO zdarzeniu albo są jego bezpośrednim skutkiem — "
                 "informacja o ZAMKNIĘCIU KONTA jest znana dopiero po odejściu klienta, a "
                 "„liczba dni od ostatniego logowania” mierzona w momencie, gdy klient już "
                 "odszedł, rośnie bez ograniczeń. Taka cecha jest niedostępna W MOMENCIE "
                 "PREDYKCJI, więc na produkcji model dostaje inne dane niż w treningu i traci "
                 "całą moc. AUC 0,99 powinno być pierwszym sygnałem ostrzegawczym — tak dobry "
                 "wynik przy prognozie zachowań ludzi prawie zawsze oznacza przeciek. Jak "
                 "wykrywać: (1) dla każdej cechy spytać, czy jest DOSTĘPNA w chwili decyzji i "
                 "czy nie jest skutkiem etykiety; (2) dzielić dane PO CZASIE (podział "
                 "CHRONOLOGICZNY, out-of-time), a nie losowo — losowy podział pozwala modelowi "
                 "„podejrzeć” przyszłość z tych samych podmiotów; (3) sprawdzać ważność cech: "
                 "pojedyncza cecha z ogromną wagą bywa przeciekiem; (4) testować model na "
                 "symulacji wdrożenia — predykcja na stanie sprzed zdarzenia, nie po."
             ),
             expect="Wyciek z przyszłości: cechy znane dopiero po odejściu; potrzebny podział "
                    "chronologiczny i audyt dostępności cech w momencie decyzji.")
]


def fill() -> None:
    register(_T)
