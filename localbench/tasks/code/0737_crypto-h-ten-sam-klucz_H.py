# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-h-ten-sam-klucz
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""crypto-h-ten-sam-klucz — Kryptografia: szyfrowanie i podpis na jednym kluczu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-ten-sam-klucz", domain="kryptografia", level=4,
             tags=["edge", "statyczna"],
             title="Kryptografia: szyfrowanie i podpis na jednym kluczu",
             prompt=(
                 "Zespół używa jednej pary kluczy do szyfrowania i do podpisywania. Wyjaśnij, "
                 "dlaczego to błąd, i opisz, do czego służy każdy z dwóch kluczy w parze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podpis", "podpisywan", "uwierzytelnien", "autentyczn", "tożsamośc", "tozsamosc"],
                 ["prywatn", "tajny", "sekretn", "nie ujawnia"],
                 ["publiczn", "jawn", "otwart", "weryfikacj"],
                 ["właściciel", "wlasciciel", "autor", "kto wysłał", "kto wyslal", "kto utworzył", "kto utworzyl"],
             ]),
             solution=(
                 "Klucze w parze mają różne zadania. SZYFROWANIE chroni treść: nadawca używa "
                 "klucza PUBLICZNEGO odbiorcy, a odbiorca odszyfrowuje swoim PRYWATNYM — tu "
                 "klucz publiczny może znać cały świat. PODPIS dowodzi AUTORSTWA i integralności: "
                 "twórca podpisuje swoim PRYWATNYM, a każdy weryfikuje PUBLICZNYM — więc podpis "
                 "identyfikuje WŁAŚCICIELA klucza prywatnego. Użycie jednej pary do obu celów "
                 "zaciera to rozróżnienie i otwiera ataki: podpisana wiadomość może być "
                 "odtworzona jako szyfrogram, a odszyfrowanie staje się dowodem tożsamości. "
                 "Praktyka: osobne klucze (i osobne certyfikaty) do szyfrowania i do podpisu, "
                 "z różnymi okresami ważności i różnym przechowywaniem."
             ),
             expect="Szyfrowanie kluczem publicznym odbiorcy, podpis kluczem prywatnym autora; nie mieszać celów.")
]


def fill() -> None:
    register(_T)
