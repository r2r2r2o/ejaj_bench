"""v-top-regex-email — Regex: walidacja adresu e-mail

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="v-top-regex-email", domain="regex", difficulty=4,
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
    print('PASS')
_test()
""",
             tags=["code"],
             expect="True / False / False. Podwójna małpa i domena bez kropki muszą zostać "
                    "odrzucone. Częsty błąd: wzorzec dopuszczający `@@` lub TLD jednoliterowe.",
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
