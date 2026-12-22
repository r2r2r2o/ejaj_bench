# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-vigenere-kod
# verifier_kind=exec
# execution_requirement=always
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
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""crypto-vigenere-kod — Kryptografia: implementacja szyfru Vigenère'a

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="crypto-vigenere-kod", domain="kryptografia", level=3, lang="pl",
         title="Kryptografia: implementacja szyfru Vigenère'a",
         prompt=("Napisz `vigenere(text, key)`, która zaszyfruje tekst kluczem (tylko A–Z, ignorując inne "
                 "znaki przy przesuwaniu klucza), zachowując wielkość liter i niezmienione znaki spoza alfabetu. "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert vigenere('ATTACKATDAWN', 'LEMON') == 'LXFOPVEFRNHR'
    assert vigenere('attackatdawn', 'lemon') == 'lxfopvefrnhr'
    assert vigenere('Hello, World!', 'KEY') == 'Rijvs, Uyvjn!'
    assert vigenere('', 'KEY') == ''
    # F0463: znaki spoza ASCII bez zmian i bez zużywania pozycji klucza.
    assert vigenere('\\u0141\\u00d3\\u0179', 'KEY') == '\\u0141\\u00d3\\u0179'
    assert vigenere('A\\u0141B', 'BC') == 'B\\u0141D'
    # Dane spoza przykładów: klucz dłuższy od tekstu, zawijanie za Z i pozycja klucza za cyframi.
    assert vigenere('Zebra 2026: xyz.', 'Klucz') == 'Jpvtz 2026: hjt.'
    assert vigenere('Ab', 'zYXWV') == 'Zz'
    assert vigenere('a-b\\nC d', 'BA') == 'b-b\\nD d'
    print('PASS')

_test()
""",
         solution="""
def vigenere(text, key):
    out = []
    ki = 0
    key = key.upper()
    for ch in text:
        # F0463: jawne zakresy ASCII — isalpha() łapie też np. Ł i zużywałoby klucz.
        if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
            shift = ord(key[ki % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)
""",
         expect="""
def vigenere(text, key):
    out = []
    ki = 0
    key = key.upper()
    for ch in text:
        # F0463: jawne zakresy ASCII — isalpha() łapie też np. Ł i zużywałoby klucz.
        if 'a' <= ch <= 'z' or 'A' <= ch <= 'Z':
            shift = ord(key[ki % len(key)]) - ord('A')
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            ki += 1
        else:
            out.append(ch)
    return ''.join(out)
""",)
]


def fill() -> None:
    register(_T)
