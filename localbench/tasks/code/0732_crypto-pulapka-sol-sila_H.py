# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-pulapka-sol-sila
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""crypto-pulapka-sol-sila — Pułapka: sól nie zastępuje entropii

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _salt_entropy(text: str) -> tuple[float, str]:
    """Ocena: 'nie' + sól nie daje entropii + potrzebny limit prób / długość."""
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    if re.search(r"^\s*(tak|yes)\b", low):
        return 0.0, "błędna odpowiedź: sól nie czyni słabego hasła bezpiecznym"
    if not re.search(r"\b(nie|nieprawda|błęd|bled)\b", low) and "nie," not in low:
        return 0.0, "brak jednoznacznej odpowiedzi 'nie'"
    parts = [
        ("sól nie dodaje entropii", ["nie dodaje entropii", "nie zwiększa entropii", "nie zmienia entropii",
                                     "nie czyni", "nie sprawi", "nie sprawia", "nie chroni przed zgadnięciem",
                                     "nie chroni przed odgadnieciem", "słabe hasło", "slabe haslo"]),
        ("potrzebny limit prób/długość", ["limit prób", "limit prob", "blokad", "dług", "dlug", "entropi",
                                          "rate limit", "throttl", "2fa", "mfa"]),
    ]
    hits, notes = 0, []
    for label, words in parts:
        ok = any(w in low for w in words)
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / len(parts), " | ".join(notes)

_T: list[Task] = [
    Task(key="crypto-pulapka-sol-sila", domain="kryptografia", level=4, lang="pl", tags=["edge"],
         title="Pułapka: sól nie zastępuje entropii",
         prompt=("Hasło to `qwerty123`. Czy dodanie losowej soli sprawi, że stanie się ono bezpieczne "
                 "przy ataku słownikowym online? Odpowiedz tak/nie i uzasadnij w dwóch zdaniach."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _salt_entropy(t),
         expect="Nie — sól chroni przed tęczowymi tablicami i identycznymi hashami, ale słabe hasło "
                "ze słownika nadal zostanie odgadnięte; potrzebna jest entropia i limit prób.")
]


def fill() -> None:
    register(_T)
