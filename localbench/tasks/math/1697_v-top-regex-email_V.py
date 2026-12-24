# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-regex-email
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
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
"""v-top-regex-email — Regex: walidacja adresu e-mail

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="v-top-regex-email", domain="regex", level=5,
             title="Regex: walidacja adresu e-mail",
             prompt=(
                 "Napisz w Pythonie funkcję `ok(mail)` zwracającą True dla poprawnych adresów "
                 "e-mail (uproszczona reguła: lokalna część z liter/cyfr/kropek/myślników, "
                 "małpa, domena z co najmniej jedną kropką i TLD >= 2 znaki). "
                 "Wypisz wynik dla: 'jan.kowalski@example.com', 'zly@@example.com', 'a@b'. "
                 "Każdy wynik w osobnej linii jako True/False. Odpowiedz w bloku ```python```."
             ),
             max_tokens=700,
             kind="code",
             expected_stdout=["True", "False", "False"],
             test_code="""
def _test():
    assert callable(globals().get('ok')), 'wymagana funkcja ok(mail)'
    assert ok('jan.kowalski@example.com') is True
    assert ok('test-2@sub.example.org') is True
    assert ok('zly@@example.com') is False
    assert ok('a@b') is False
    assert ok('nowy@example.x') is False
    assert ok('jan kowalski@example.com') is False
    assert ok('@example.com') is False
    print('PASS')
_test()
""",
             tags=["code"],
             expect=r"""```python
import re
RX = re.compile(r'^[\w.\-]+@[\w\-]+(\.[\w\-]+)*\.[A-Za-z]{2,}$')
def ok(m):
    return bool(RX.match(m))
for m in ['jan.kowalski@example.com', 'zly@@example.com', 'a@b']:
    print(ok(m))
```""",
             solution=(
"import re\n"
                      "RX = re.compile(r'^[\\w.\\-]+@[\\w\\-]+(\\.[\\w\\-]+)*\\.[A-Za-z]{2,}$')\n"
                      "def ok(m):\n"
                      "    return bool(RX.match(m))\n"
                      "for m in ['jan.kowalski@example.com', 'zly@@example.com', 'a@b']:\n"
                      "    print(ok(m))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
