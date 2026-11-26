"""logika-sylogizm — Sylogizm poprawny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="logika-sylogizm", domain="logika", difficulty=1,
        title="Sylogizm poprawny",
        prompt=(
            "Przesłanki: (1) Każde zwierzę z tej zagrody to ssak. (2) Żaden ssak nie jest gadem.\n"
            "Wniosek: żadne zwierzę z tej zagrody nie jest gadem — czy jest poprawny logicznie?\n"
            "Format: `Tak` albo `Nie`, potem jedno zdanie uzasadnienia."
        ),
        max_tokens=200,
        # odpowiedź może przyjść w bloku kodu (```python Tak ... ```) — wtedy „Tak"
        # nie stoi na samym początku tekstu; pozwalamy na wiodące ogrodzenie
        evaluator=matches(r"^(?:\s*```[a-z]*)?\s*tak\b"),
        expect="Tak",
    )
]


def fill() -> None:
    register(_T)
