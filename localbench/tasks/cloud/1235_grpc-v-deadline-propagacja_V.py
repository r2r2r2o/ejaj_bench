# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-v-deadline-propagacja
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
"""grpc-v-deadline-propagacja — gRPC: termin nie dociera do dalszej usługi

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-deadline-propagacja", domain="grpc", level=5,
             tags=["statyczna"],
             title="gRPC: termin nie dociera do dalszej usługi",
             prompt=(
                 "Klient ustawia termin wywołania, ale usługa pośrednia wywołuje kolejną bez "
                 "terminu; po przekroczeniu czasu pracy nie ubywa. Wyjaśnij, jak termin powinien "
                 "podróżować i co się dzieje, gdy go zgubimy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["propagacj", "przekaz", "przekaż", "dziedzicz", "przenos", "nagłów", "naglow"],
                 ["pozostał", "pozostal", "budżet", "odejmij", "zmniejsz", "resztk", "część", "czesc"],
                 ["osierocon", "sierot", "dalej pracuj", "pracuje mimo", "marnuj", "zużywa", "zuzywa"],
                 ["anulow", "cancel", "przerwij", "rozgłoś", "rozglos", "kaskad"],
                 ["mniejsze", "krótsz", "krotsz", "nie dłuższ", "nie dluzsz", "najkrótsz", "najkrotsz",
                  "minimum", "min("],
             ]),
             solution=("Termin jest częścią kontekstu RPC. Usługa pośrednia powinna zachować lub "
                       "przekazać kontekst oraz pozostały budżet i ustawić deadline nie dłuższy niż "
                       "przychodzący. Automatyczna propagacja zależy od implementacji: według dokumentacji "
                       "gRPC Java i Go mają ją domyślnie, w C++ wymaga włączenia; nie zawsze trzeba ręcznie "
                       "tworzyć nagłówek. Gdy zgubimy termin, osierocone wywołania dalej pracują i marnują "
                       "zasoby. Obsłuż anulowanie i zakończ pracę po upływie minimum z pozostałego "
                       "budżetu i lokalnego limitu."),
             expect="""Zachować kontekst i pozostały budżet; propagacja zależy od runtime, obsłużyć anulowanie i zapobiec osieroconym wywołaniom.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: mniejsze, krótsz, krotsz, nie dłuższ, nie dluzsz, najkrótsz, najkrotsz, minimum, min(.""")
]


def fill() -> None:
    register(_T)
