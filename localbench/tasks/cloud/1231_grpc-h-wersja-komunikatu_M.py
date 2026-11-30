# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=grpc-h-wersja-komunikatu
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
"""grpc-h-wersja-komunikatu — gRPC: nowe pole wywróciło starego klienta

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-wersja-komunikatu", domain="grpc", level=3,
             tags=["statyczna"],
             title="gRPC: nowe pole wywróciło starego klienta",
             prompt=(
                 "Do komunikatu dodano pole i usunięto inne, po czym starsi klienci zaczęli "
                 "otrzymywać błędne wartości. Wyjaśnij regułę zgodności i jak zmienić schemat "
                 "poprawnie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["numer", "numera", "tag", "identyfikator", "kolejny", "wolny"],
                 ["nie usuwaj", "nie wolno usuwa", "zarezerw", "reserved", "zakaz", "deprecat", "wycof"],
                 ["zgodnoś", "zgodnos", "kompatybiln", "wstecz", "stary klient"],
                 ["opcjonaln", "optional", "domyśln", "domysln", "brak wartości", "zero", "puste"],
             ]),
             solution=(
                 "W formacie komunikatu pole identyfikuje NUMER, nie nazwa — a numery muszą "
                 "zostać niezmienne. USUNIĘCIE pola i użycie tego NUMERU ponownie sprawia, że "
                 "stary klient czyta nowe dane pod starą interpretacją, więc dostaje bzdury. "
                 "Reguła ZGODNOŚCI WSTECZ: numerów nigdy nie wolno zwalniać ani przenumerowywać "
                 "— usuwanemu polu nadaje się status WYCOFANEGO i oznacza jako ZAREZERWOWANY "
                 "(reserved), a nowe pola biorą KOLEJNY WOLNY numer. Pola dodawane są zawsze "
                 "OPCJONALNE, z sensowną wartością DOMYŚLNĄ, a klient musi znieść ich BRAK."
             ),
             expect="""Numer pola jest tożsamością; nie zwalniać numerów, reserved, nowe pola opcjonalne z domyślną.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zgodnoś, zgodnos, kompatybiln, wstecz, stary klient.""")
]


def fill() -> None:
    register(_T)
