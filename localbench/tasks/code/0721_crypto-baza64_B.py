# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-baza64
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""crypto-baza64 — Kryptografia: Base64 (kodowanie, nie szyfrowanie)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _encoded_answer(text: str, label: str, expected: str, alphabet: str) -> bool:
    tokens = re.findall(rf"(?i:\b{label})\s*:\s*[`\"']*([{alphabet}]+)(?![\w+/=-])", text)
    return bool(tokens) and all(token == expected for token in tokens)

def _asserts(text: str, claim: str) -> bool:
    return any(not re.search(r"\b(?:nie|czy)\s+$", text[:m.start()]) for m in re.finditer(claim, text))

def _claims_confidentiality(text: str) -> bool:
    return _asserts(text, r"\b(?:zapewnia|gwarantuje|daje)\s+(?:\w+\s+){0,2}poufnosc\w*")

def _b64(text: str) -> tuple[float, str]:
    """F0459: etykietowany token Base64 z oryginalną wielkością liter."""
    from localbench.static_eval import _norm

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    # Jedyny kanoniczny zapis Base64 bajtów b'Ala'.
    cipher_ok = _encoded_answer(body, "base64", "QWxh", "A-Za-z0-9+/=")
    low = _norm(body)
    expl_ok = not _claims_confidentiality(low) and any(a in low for a in (
        "nie zapewnia poufnosci", "nie daje poufnosci", "brak poufnosci",
        "nie jest szyfrowaniem", "nie szyfruje", "nie szyfrowanie", "jawne kodowanie",
        "kazdy moze odkodow", "kazdy moze zdekodow", "bez klucza"))
    score = 0.5 * cipher_ok + 0.5 * expl_ok
    return round(score, 2), f"token={'ok' if cipher_ok else 'NIE'} | wyjasnienie={'ok' if expl_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="crypto-baza64", domain="kryptografia", level=1, lang="pl",
         title="Kryptografia: Base64 (kodowanie, nie szyfrowanie)",
         prompt=("Zakoduj tekst `Ala` w Base64 i odpowiedz jednym zdaniem, czy Base64 zapewnia poufność. "
                 "Format: `Base64: <wynik>` + jedno zdanie."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _b64(t),
         expect="Base64: QWxh — to kodowanie (każdy może odkodować), nie szyfrowanie.")
]


def fill() -> None:
    register(_T)
