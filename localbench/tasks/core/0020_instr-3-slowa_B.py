"""instr-3-slowa — Ścisły limit słów

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _three_words(text: str) -> tuple[float, str]:
    import re

    # Odpowiedź może przyjść w bloku kodu — wtedy język z ogrodzenia (```python)
    # jest licznikiem jako CZWARTE „słowo". Ogrodzenia usuwamy PRZED liczeniem.
    body = re.sub(r"```[A-Za-z0-9_+-]*", " ", text or "").replace("`", " ")
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]+", body)
    ok = len(words) == 3 and "niebiesk" in body.lower() and not (text or "").rstrip().endswith(".")
    return (1.0 if ok else 0.0), f"{len(words)} słów: {body.strip()[:60]!r}"

_T: list[Task] = [
    Task(
        key="instr-3-slowa", domain="instrukcje", difficulty=1,
        title="Ścisły limit słów",
        prompt=(
            "Odpowiedz na pytanie: jakiego koloru jest bezchmurne niebo w ciągu dnia?\n"
            "Warunek: dokładnie 3 słowa, bez kropki na końcu."
        ),
        max_tokens=150,
        expect="Niebo jest niebieskie",
        evaluator=lambda text, _r=(""): _three_words(text),
    )
]


def fill() -> None:
    register(_T)
