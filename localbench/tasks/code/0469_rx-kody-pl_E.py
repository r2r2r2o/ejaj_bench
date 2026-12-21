# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-kody-pl
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""rx-kody-pl — Regex: wyciąganie kodu pocztowego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-kody-pl", domain="regex", level=2, lang="pl", title="Regex: wyciąganie kodu pocztowego",
         prompt=("Z tekstu wyciągnij polskie kody pocztowe w formacie `XX-XXX`. Napisz wzorzec i użyj go tak, "
                 "żeby wyciągał listę wszystkich kodów z tekstu (np. `re.findall`). Zdefiniuj funkcję `kody(text)` zwracającą tę listę. Zwróć kod python w ```python.\n\n"
                 "Tekst: `Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.`"),
         max_tokens=400, kind="code",
         test_code="""
def _test():
    assert callable(globals().get('kody')), 'wymagana funkcja kody(text)'
    assert kody('Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.') == ['15-001', '00-950']
    assert kody('Kody 12-345 i 90-001; kod błędny 12345.') == ['12-345', '90-001']
    assert kody('(00-001), 001-234, 19-9999; [90-990] i ponownie 00-001.') == ['00-001', '90-990', '00-001']
    assert kody('Brak kodów') == []
    print('PASS')
_test()
""",
         solution="""import re

RE = r"\\b\\d{2}-\\d{3}\\b"


def kody(text):
    return re.findall(RE, text)
""",
         expect='import re\n\nRE = r"\\b\\d{2}-\\d{3}\\b"\n\n\ndef kody(text):\n    return re.findall(RE, text)\n',)
]


def fill() -> None:
    register(_T)
