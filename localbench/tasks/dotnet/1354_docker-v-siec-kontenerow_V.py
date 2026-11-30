# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-v-siec-kontenerow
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
"""docker-v-siec-kontenerow — Docker: dlaczego `localhost` nie działa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-siec-kontenerow", domain="docker", level=5, tags=["statyczna"],
             title="Docker: dlaczego `localhost` nie działa (very hard)",
             prompt=(
                 "Dwie usługi w compose nie mogą się połączyć: w konfiguracji jest "
                 "`DB_HOST=localhost`. Jaka jest przyczyna i jakie są poprawne adresy?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["własn", "wlasn", "izolowan", "sieć własn", "network namespace", "osobn"],
                 ["nazwa usługi", "nazwa uslugi", "nazw usług", "nazw uslug", "service name",
                  "nazwie usługi", "po nazwie usługi", "host = nazwa"],
                 ["dns", "rozwiąz", "rozwiaz", "rozwiązywanie nazw"],
                 ["sieć", "network", "ta sama sieć", "ta sama siec", "wspólna"],
                 ["host.docker.internal", "host.docker", "gateway", "brama", "ip hosta"],
             ]),
             solution=(
                 "Każdy kontener ma WŁASNĄ sieć (network namespace), więc `localhost` wskazuje na "
                 "sam kontener, a nie na bazę w innym. W compose poprawne adresy to NAZWA USŁUGI "
                 "(np. `DB_HOST=db`), którą rozwiązuje wbudowany DNS Dockera — o ile kontenery są w "
                 "TEJ SAMEJ sieci. Aby dobić się do usługi na hoście, używa się "
                 "`host.docker.internal` lub adresu bramy sieci."
             ),
             expect="""localhost to własny kontener; używaj nazwy usługi (DNS) w tej samej sieci.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nazwa usługi, nazwa uslugi, nazw usług, nazw uslug, service name, nazwie usługi, po nazwie usługi, host = nazwa, host.docker.internal, host.docker, gateway, brama, ip hosta.""")
]


def fill() -> None:
    register(_T)
