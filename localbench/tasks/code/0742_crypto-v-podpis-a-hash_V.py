# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-v-podpis-a-hash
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
"""crypto-v-podpis-a-hash — Kryptografia: własny schemat podpisu z samym skrótem

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-v-podpis-a-hash", domain="kryptografia", level=5,
             tags=["statyczna"],
             title="Kryptografia: własny schemat podpisu z samym skrótem",
             prompt=(
                 "Zespół podpisuje dokument, szyfrując jego skrót kluczem prywatnym, i twierdzi, "
                 "że to bezpieczny podpis. Wyjaśnij, które elementy tego podejścia są poprawne, "
                 "a których brakuje."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["funkcj skrótu", "funkcj skrotu", "hash", "streszczen", "skracan"],
                 ["kolizj", "drugie odwzorowanie", "kolizyj", "odporn"],
                 ["dopełnien", "dopelnien", "padding", "schemat", "standard", "pss", "pkcs"],
                 ["domena", "kontekst", "faktur", "co podpisano", "co podpisano", "przeznaczen", "oddziel"],
             ]),
             solution=(
                 "Poprawne: podpisywanie SKRÓTU, a nie całego dokumentu (szybkość, stały "
                 "rozmiar), oraz użycie klucza PRYWATNEGO. Brakuje trzech rzeczy. (1) HASH — "
                 "FUNKCJA SKRÓTU — musi być ODPORNA NA KOLIZJE: skrót z kolizją pozwala podłożyć inny "
                 "dokument o tym samym skrócie i podpis nadal pasuje. (2) DOPEŁNIENIE według "
                 "standardu (PSS albo PKCS#1) — bez niego schemat staje się podatny na "
                 "manipulacje strukturą; „szyfrowanie skrótu” to nie to samo co podpis z "
                 "dopełnieniem. (3) DOMENA/KONTEKST: bez znacznika, co podpisano, podpis od "
                 "jednego dokumentu bywa przenoszony do innego. Wniosek: nie budować własnego "
                 "schematu — używać gotowej biblioteki z ustalonym trybem podpisu."
             ),
             expect="""Skrót odporny na kolizje, standardowe dopełnienie, oznaczenie kontekstu; użyć gotowej biblioteki.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: funkcj skrótu, funkcj skrotu, hash, streszczen, skracan.""")
]


def fill() -> None:
    register(_T)
