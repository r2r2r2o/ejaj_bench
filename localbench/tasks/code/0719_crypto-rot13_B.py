"""crypto-rot13 — Kryptografia: ROT13 (banalne)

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

def _rot13(text: str) -> tuple[float, str]:
    """F0458: szyfrogram case-sensitive + wyjaśnienie niezależnie."""
    from localbench.static_eval import _norm

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    cipher_ok = _encoded_answer(body, "rot13", "Uryyb", "A-Za-z")
    low = _norm(body)
    # „nie szyfr(owanie)" jest w prompcie — wyjaśnienie wymaga klucza,
    # poufności albo odwracalności, nie echa pytania.
    expl_ok = any(a in low for a in (
        "to tylko podstawienie bez klucza", "wiec nie daje zadnej poufnosci",
        "bez klucza", "brak klucza", "nie ma klucza", "nie uzywa klucza", "nie wymaga klucza",
        "nie daje poufnosci", "nie zapewnia poufnosci", "odwracaln", "kazdy odwroci"))
    expl_ok = expl_ok and not _claims_confidentiality(low) and not _asserts(
        low, r"\b(?:uzywa|wymaga|potrzebuje)\s+(?:tajnego\s+)?klucza\b")
    score = 0.5 * cipher_ok + 0.5 * expl_ok
    return round(score, 2), f"szyfrogram={'ok' if cipher_ok else 'NIE'} | wyjasnienie={'ok' if expl_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="crypto-rot13", domain="kryptografia", difficulty=1, lang="pl",
         title="Kryptografia: ROT13 (banalne)",
         prompt="Zaszyfruj ROT13 słowo `Hello` i wyjaśnij jednym zdaniem, dlaczego ROT13 to nie szyfrowanie. "
                "Format: `ROT13: <wynik>` + jedno zdanie.",
         max_tokens=250,
         evaluator=lambda t, _=(""): _rot13(t),
         expect="ROT13: Uryyb — to tylko podstawienie bez klucza (trywialnie odwracalne), więc nie daje "
                "żadnej poufności.")
]


def fill() -> None:
    register(_T)
