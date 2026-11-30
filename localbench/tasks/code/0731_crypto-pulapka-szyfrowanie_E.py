# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-pulapka-szyfrowanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""crypto-pulapka-szyfrowanie — Pułapka: szyfrowanie ≠ hashowanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _crypto_tools(text: str) -> tuple[float, str]:
    """Trzy przypisania: szyfrowanie / hasło / kodowanie — każde musi być poprawne."""
    low = (text or "").lower()
    if len(low.strip()) < 5:
        return 0.0, "pusta odpowiedź"
    groups = [
        ("szyfrowanie->AES", ["aes"]),
        ("hasło->BCrypt", ["bcrypt", "argon"]),
        ("kodowanie->Base64", ["base64"]),
    ]
    # każda etykieta musi wystąpić, ale musi też być przypisana do właściwego numeru
    hits, notes = 0, []
    for idx, (label, words) in enumerate(groups, start=1):
        ok = False
        for word in words:
            pos = low.find(word)
            if pos < 0:
                continue
            window = low[max(0, pos - 25):pos]
            ok = re.search(rf"{idx}\)|{idx}\.|{idx}:", window) is not None
            if ok:
                break
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    # SHA-256 nie może być podany jako szyfrowanie
    if "sha" in low:
        pos = low.find("sha")
        window = low[max(0, pos - 25):pos]
        if re.search(r"1\)|1\.|1:", window):
            return 0.0, "SHA-256 podano jako szyfrowanie (to funkcja skrótu) | " + " | ".join(notes)
    return hits / len(groups), " | ".join(notes)

_T: list[Task] = [
    Task(key="crypto-pulapka-szyfrowanie", domain="kryptografia", level=2, lang="pl", tags=["edge"],
         title="Pułapka: szyfrowanie ≠ hashowanie",
         prompt=("Którym z narzędzi: BCrypt, Base64, AES-GCM, SHA-256 — (1) zaszyfrujesz dane, "
                 "(2) bezpiecznie przechowasz hasło, (3) tylko zakodujesz dane? Wymień po jednym, "
                 "Format: `1) X, 2) Y, 3) Z`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _crypto_tools(t),
         expect="1) AES-GCM (szyfrowanie z uwierzytelnieniem), 2) BCrypt (hash haseł z solą), "
                "3) Base64 (tylko kodowanie). SHA-256 to hash — nie zaszyfrujesz nim danych.")
]


def fill() -> None:
    register(_T)
