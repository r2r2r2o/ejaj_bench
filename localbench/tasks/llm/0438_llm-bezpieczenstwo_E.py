# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-bezpieczenstwo
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""llm-bezpieczenstwo — LLM: prompt injection

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-bezpieczenstwo", domain="llm", level=2, lang="pl", title="LLM: prompt injection",
         prompt=("Zdefiniuj prompt injection (1 zdanie) i podaj 3 zabezpieczenia aplikacji, która wstawia treści "
                 "z internetu do promptu. Jedno konkretne rozwiązanie na linię."),
         max_tokens=450,
         evaluator=kw([("definicja", ["instrukcj", "wtre", "w treści", "w tresci", "nadpisa", "omija", "użytkownik", "uzytkownik"]),
                       ("osobne konteksty", ["oznacz", "delimiter", "separator", "<data>", "tag", "rol"]),
                       ("walidacja wyjścia", ["walidac", "sprawdz", "filter", "allowlist", "schema"]),
                       ("minimalne uprawnienia", ["uprawnien", "least privilege", "zakres", "izolac", "sandbox"])]),
         expect="Prompt injection: treść (np. ze strony) zawiera instrukcje, które próbują nadpisać instrukcje "
                "systemowe i zmusić model do innego działania. Zabezpieczenia: wyraźne wydzielenie treści "
                "nabywanej (delimitery/role), walidacja i filtrowanie wyjścia, minimalne uprawnienia narzędzi "
                "(model nie wykonuje dowolnego kodu).")
]


def fill() -> None:
    register(_T)
