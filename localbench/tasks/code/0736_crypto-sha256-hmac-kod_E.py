"""crypto-sha256-hmac-kod — Kryptografia: HMAC-SHA256

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import hashlib

_T: list[Task] = [
    Task(key="crypto-sha256-hmac-kod", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: HMAC-SHA256",
         prompt=("Napisz `sign(key, message)` zwracającą heksadecymalny HMAC-SHA256 (użyj `hmac` + `hashlib` "
                 "ze standardowej biblioteki). Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert sign(b'key', b'The quick brown fox jumps over the lazy dog') == \\
        'f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8'
    assert sign(b'', b'') == 'b613679a0814d9ec772f95d778c35fc5ff1697c493715653c6c712144292c5ad'
    assert len(sign(b'k', b'm')) == 64
    print('PASS')

_test()
""",
         solution="""
import hashlib
import hmac


def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()
""")
]


def fill() -> None:
    register(_T)
