# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-v-rownowazenie-polaczen
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""grpc-v-rownowazenie-polaczen — gRPC: dziesięć instancji, a obciążona jedna

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-rownowazenie-polaczen", domain="grpc", level=5,
             tags=["statyczna"],
             title="gRPC: dziesięć instancji, a obciążona jedna",
             prompt=(
                 "Za usługą stoi dziesięć instancji, ale niemal cały ruch idzie do jednej. "
                 "Wyjaśnij, dlaczego zwykły balanser tu nie wystarcza, i co zmienić."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["połączen", "polaczen", "trwał", "trwal", "długo żyj", "dlugo zyj", "kanał", "kanal"],
                 ["warstw", "l4", "transport", "tcp", "na połączen", "na polaczen", "nie widzi żądań", "nie widzi zadan"],
                 ["żądani", "zadan", "wywołań", "wywolan", "request", "poziom aplikacji", "l7"],
                 ["równoważ", "rownowaz", "balans", "rozproszen", "rozłoż", "rozloz", "round robin", "polityk"],
             ]),
             solution=(
                 "Problem to TRWAŁE POŁĄCZENIE: kanał gRPC utrzymuje jedno DŁUGO ŻYJĄCE "
                 "połączenie, a balanser działający w WARSTWIE TRANSPORTU (L4) widzi tylko TCP — "
                 "NIE WIDZI POJEDYNCZYCH ŻĄDAŃ, więc raz wybrane połączenie zostaje na jednej "
                 "instancji. Rozwiązania: (1) RÓWNOWAŻENIE NA POZIOMIE APLIKACJI (L7), które "
                 "patrzy na WYWOŁANIA, a nie na połączenia; (2) odpowiednia POLITYKA po stronie "
                 "klienta z listą instancji i rozkładem round robin; (3) rozbicie jednego kanału "
                 "na wiele albo okresowe odświeżanie połączeń. Często wystarczy włączyć "
                 "rozwiązywanie nazw przez usługę odkrywania i odpytywanie o instancje, zamiast "
                 "trzymania jednego adresu wirtualnego."
             ),
             expect="Trwałe połączenie sprawia, że L4 widzi tylko TCP; równoważenie L7 lub polityka klienta.")
]


def fill() -> None:
    register(_T)
