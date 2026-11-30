# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-v-tryb-operacji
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
"""crypto-v-tryb-operacji — Kryptografia: zaszyfrowane bloki można przestawiać

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-v-tryb-operacji", domain="kryptografia", level=5,
             tags=["statyczna"],
             title="Kryptografia: zaszyfrowane bloki można przestawiać",
             prompt=(
                 "Szyfrowanie blokowe w najprostszym ustawieniu daje szyfrogram, w którym "
                 "atakujący potrafi przestawić i powtórzyć fragmenty, a odbiorca tego nie "
                 "zauważa. Wyjaśnij, czego brakuje w takim ustawieniu, i jak zbudować "
                 "szyfrowanie odporne na manipulację."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["tryb", "cbc", "ecb", "ctr", "łączen", "laczen", "łańcuch", "lancuch", "sposób użycia"],
                 ["integralnośc", "integralnos", "autentyczn", "uwierzytelnien", "manipulacj", "modyfikacj"],
                 ["nonce", "iv", "wektor", "inicjalizacyjn", "unikaln", "losow", "powtórzon", "powtorzon"],
                 ["aead", "gcm", "mac", "hmac", "tag", "szyfruj potem", "encrypt then mac", "uwierzytelnione"],
             ]),
             solution=(
                 "Prosty TRYB pracy (np. dzielenie na niezależne BLOKI) nie wiąże bloków ze "
                 "sobą, więc przestawienie albo powtórzenie bloku daje inny tekst, którego nikt "
                 "nie wykryje — brakuje INTEGRALNOŚCI. Rozwiązania: (1) tryb ŁAŃCUCHOWY z "
                 "losowym, UNIKALNYM wektorem inicjalizacyjnym (NONCE) wiąże bloki, ale nadal "
                 "nie daje autentyczności; (2) tryb uwierzytelnionego szyfrowania (AEAD, np. "
                 "GCM), który dokłada TAG i wykrywa każdą modyfikację; (3) klasycznie: szyfruj, "
                 "potem licz MAC i weryfikuj PRZED odszyfrowaniem (encrypt-then-MAC). "
                 "Praktyka: używać AEAD, nonce generować losowo i nigdy nie POWTARZAĆ przy tym "
                 "samym kluczu — powtórzenie nonce w GCM łamie poufność i pozwala podrobić tag."
             ),
             expect="Brak integralności w prostym trybie; AEAD/GCM albo szyfruj-potem-MAC, unikalny nonce.")
]


def fill() -> None:
    register(_T)
