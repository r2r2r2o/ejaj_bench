# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-sha256-hmac-kod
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
"""crypto-sha256-hmac-kod — Kryptografia: HMAC-SHA256

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import hashlib

_T: list[Task] = [
    Task(key="crypto-sha256-hmac-kod", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: HMAC-SHA256",
         prompt=("Napisz `sign(key, message)` zwracającą heksadecymalny HMAC-SHA256 (użyj `hmac` + `hashlib` "
                 "ze standardowej biblioteki). Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert sign(b'key', b'The quick brown fox jumps over the lazy dog') == \\
        'f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8'
    assert sign(b'', b'') == 'b613679a0814d9ec772f95d778c35fc5ff1697c493715653c6c712144292c5ad'
    assert sign(b'k', b'm') == 'b60090e3052297aeb5a080889ce2fc4bca957e756faeb4df7d31800ca1e771ec'
    assert sign(bytes([255, 0]), bytes([97, 0, 98, 255])) == \\
        '86f5aae38153eb5c4df6ce6ee923a69b74e4b8bc08de6d99bc3dad06461c4760'
    # RFC 4231, przypadek 6: klucz dłuższy od bloku SHA-256.
    assert sign(bytes([0xaa]) * 131, b'Test Using Larger Than Block-Size Key - Hash Key First') == \\
        '60e431591ee0b67f0d8a26aacbf5b77f8e0bc6213728c5140546040f0ee37f54'
    print('PASS')

_test()
""",
         solution="""
import hashlib
import hmac


def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()
""",
         expect="""
import hashlib
import hmac


def sign(key, message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()
""",)
]


def fill() -> None:
    register(_T)
