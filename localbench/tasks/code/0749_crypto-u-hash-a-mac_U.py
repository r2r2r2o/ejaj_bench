"""crypto-u-hash-a-mac — Kryptografia: skrót z kluczem zamiast HMAC (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='crypto-u-hash-a-mac', domain='kryptografia',
             difficulty=5,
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
             solution='Skróty z rodziny SHA-2 zbudowano w schemacie Merkle-Damgårda: wynik zależy od stanu wewnętrznego, który można odtworzyć z samego SKRÓTU. Jeśli schemat liczy H(klucz || komunikat), atakujący znający skrót i DŁUGOŚĆ klucza może policzyć poprawny skrót dla komunikatu PRZEDŁUŻONEGO o doklejone dane — bez znajomości klucza (atak length extension). Poprawny zamiennik to HMAC, który dwukrotnie miesza klucz z funkcją skrótu w sposób odporny na przedłużenie, albo nowsze konstrukcje (SHA-3, BLAKE2 z kluczem). Uwaga: samo odwrócenie kolejności (komunikat || klucz) też nie jest dobre — prowadzi do innych ataków. Zasada: do uwierzytelniania komunikatu używać HMAC, nie „skrótu z kluczem”.')
]


def fill() -> None:
    register(_T)
