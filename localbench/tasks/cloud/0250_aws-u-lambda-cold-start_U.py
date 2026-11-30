# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=aws-u-lambda-cold-start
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
"""aws-u-lambda-cold-start — AWS: Lambda w VPC i cold start (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-u-lambda-cold-start", domain="aws", level=6, tags=["statyczna"],
             title="AWS: Lambda w VPC i cold start (ultra hard)",
             prompt=(
                 "Funkcja Lambda w prywatnych podsieciach VPC ma czasy odpowiedzi: "
                 "pierwsze wywołanie 9 s, kolejne 60 ms. Funkcja łączy się z bazą RDS "
                 "w tej samej VPC przez nazwę DNS.\n"
                 "a) Dlaczego pierwsze wywołanie jest tak wolne — podaj mechanizm.\n"
                 "b) Co się dzieje przy każdym nowym „zimnym” środowisku?\n"
                 "c) Jakie dwie zmiany to naprawiają?\n"
                 "d) Dlaczego zwiększenie pamięci pomaga?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["elastic network interface", "interfejs sieciow", "eni w vpc"],
                 ["hyperplane", "zarządzan", "zarzadzan", "przydział", "atach", "przyłącz", "przylacz"],
                 ["provisioned concurrency", "wstępnie", "wstepnie", "gotow"],
                 ["rds proxy", "proxy", "pula", "pool", "połączeni", "polaczeni"],
                 ["warm", "ciepł", "ciepl", "utrzymuj", "reuse"],
                 ["pamięć proporcjonalnie", "pamiec proporcjonalnie", "cpu", "vCPU", "więcej cpu", "wiecej cpu"],
             ]),
             solution=(
                 'a) Historycznie ENI (interfejs sieciowy w VPC) był tworzony przy '
                 'każdym zimnym środowisku — to trwało sekundy. Dziś AWS używa Hyperplane, '
                 'ale nadal pierwsze wywołanie płaci za inicjalizację środowiska i '
                 'połączenia (TLS do RDS).\n'
                 'b) Każde nowe „zimne” środowisko powtarza ten koszt — stąd skoki 9 s '
                 'przy skalowaniu, bo równoległe wywołania tworzą nowe instancje.\n'
                 'c) (1) Provisioned Concurrency / utrzymywanie ciepłych środowisk, '
                 '(2) RDS Proxy — pula połączeń, żeby Lambda nie otwierała nowego '
                 'połączenia do bazy przy każdym zimnym starcie.\n'
                 'd) W Lambdzie pamięć jest sprzężona z CPU proporcjonalnie — więcej '
                 'pamięci = więcej vCPU = szybsza inicjalizacja i szybsze połączenie.'
             ),
             expect="""ENI/Hyperplane + inicjalizacja połączeń; Provisioned Concurrency + RDS Proxy; pamięć=CPU.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: elastic network interface, interfejs sieciow, eni w vpc, warm, ciepł, ciepl, utrzymuj, reuse.""")
]


def fill() -> None:
    register(_T)
