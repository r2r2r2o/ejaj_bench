# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-regex
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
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
"""debug-regex — Błąd w wyrażeniu regularnym

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(
        key="debug-regex", domain="debug", level=3, lang="pl",
        title="Błąd w wyrażeniu regularnym",
        prompt=(
            "Funkcja ma walidować kod pocztowy w formacie `NN-NNN` i zwracać bool. Obecnie akceptuje "
            "niepoprawne wartości (np. litery). Napraw ją, używając wyrażenia regularnego. Zwróć kod w ```python.\n\n"
            "```python\n"
            "import re\n\n"
            "def is_postal(code):\n"
            "    return re.match(r'\\\\d-NNN', code) is not None\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    # Polecenie wymaga typu bool, a nie obiektu dopasowania.
    for good in ('12-345', '00-950', '99-999'):
        assert is_postal(good) is True, good
    # Kotwiczenie: `$` dopuszcza końcowe \\n, `search` dopuszcza znaki przed kodem.
    for bad in ('1-2345', 'AB-123', '12345', '12-3456', '123-456', '112-345', 'X12-345',
                '12-34', '12-34a', '12_345', '12 345', '12-345\\n', ' 12-345', '12-345 ', ''):
        assert is_postal(bad) is False, repr(bad)
    print('PASS')

_test()
""",
        solution="""
import re

def is_postal(code):
    return re.fullmatch(r'\\d{2}-\\d{3}', code or '') is not None
""",
        expect=r"""
import re

def is_postal(code):
    return re.fullmatch(r'\d{2}-\d{3}', code or '') is not None
""",
    )
]


def fill() -> None:
    register(_T)
