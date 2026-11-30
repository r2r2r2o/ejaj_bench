# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-u-hash-a-mac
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""crypto-u-hash-a-mac — Kryptografia: skrót z kluczem zamiast HMAC (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='crypto-u-hash-a-mac', domain='kryptografia',
             level=6,
             tags=[],
             title='Kryptografia: skrót z kluczem zamiast HMAC (U)',
             prompt='Schemat uwierzytelniania liczy skrót z konkatenacji klucza i komunikatu. Wygląda bezpiecznie, a jest podatny na atak przedłużenia. Wyjaśnij atak i podaj poprawny zamiennik.',
             max_tokens=1100,
             evaluator=must_have([
                 ['length extension', 'stanu wewnętrznego', 'stanu wewnetrznego'],
                 ['hmac'],
                 ['sha-2', 'sha2', 'merkle', 'damgård', 'damgard'],
                 ['hmac', 'dwukrotnie miesza klucz'],
             ]),
             solution='Skróty z rodziny SHA-2 zbudowano w schemacie Merkle-Damgårda: wynik zależy od stanu wewnętrznego, który można odtworzyć z samego SKRÓTU. Jeśli schemat liczy H(klucz || komunikat), atakujący znający skrót i DŁUGOŚĆ klucza może policzyć poprawny skrót dla komunikatu PRZEDŁUŻONEGO o doklejone dane — bez znajomości klucza (atak length extension). Poprawny zamiennik to HMAC, który dwukrotnie miesza klucz z funkcją skrótu w sposób odporny na przedłużenie, albo nowsze konstrukcje (SHA-3, BLAKE2 z kluczem). Uwaga: samo odwrócenie kolejności (komunikat || klucz) też nie jest dobre — prowadzi do innych ataków. Zasada: do uwierzytelniania komunikatu używać HMAC, nie „skrótu z kluczem”.', expect="""Skróty z rodziny SHA-2 zbudowano w schemacie Merkle-Damgårda: wynik zależy od stanu wewnętrznego, który można odtworzyć z samego SKRÓTU. Jeśli schemat liczy H(klucz || komunikat), atakujący znający skrót i DŁUGOŚĆ klucza może policzyć poprawny skrót dla komunikatu PRZEDŁUŻONEGO o doklejone dane — bez znajomości klucza (atak length extension). Poprawny zamiennik to HMAC, który dwukrotnie miesza klucz z funkcją skrótu w sposób odporny na przedłużenie, albo nowsze konstrukcje (SHA-3, BLAKE2 z kluczem). Uwaga: samo odwrócenie kolejności (komunikat || klucz) też nie jest dobre — prowadzi do innych ataków. Zasada: do uwierzytelniania komunikatu używać HMAC, nie „skrótu z kluczem”.""")
]


def fill() -> None:
    register(_T)
