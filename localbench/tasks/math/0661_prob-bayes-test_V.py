"""prob-bayes-test — Prawdopodobieństwo: twierdzenie Bayesa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _bayes(text: str) -> tuple[float, str]:
    """Posterior 0,0099/0,0594 = 16,666…%: wymaga procentu poprawnie
    zaokrąglonego do 0,1, tj. 16,7 (F0431). Dawny predykat `16\\d*`
    zaliczał 16,0%, 16% i 16,6%."""
    import re as _re

    from localbench.util import has_asserted_number, is_global_flip

    body = text or ""
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if is_global_flip(body):
        return 0.0, "odwrócona konkluzja"
    found = []
    for pat in (r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*%(?![\d%])",
                r"P\s*\(\s*chora\s*\|\s*\+\s*\)\s*=\s*(\d+(?:[.,]\d+)?)"):
        for m in _re.finditer(pat, body):
            try:
                found.append(float(m.group(1).replace(",", ".")))
            except ValueError:
                pass
    for val in found:
        if 16.65 <= val < 16.75 and has_asserted_number(body, val, 1e-9):
            return 1.0, f"trafiono {val:g}%"
    return 0.0, f"oczekiwano ≈16,7%, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="prob-bayes-test", domain="prawdopodobienstwo", difficulty=4, lang="pl", title="Prawdopodobieństwo: twierdzenie Bayesa",
         prompt=("Choroba występuje u 1% populacji. Test ma czułość 99% i swoistość 95%. Jaka jest szansa, że "
                 "osoba z wynikiem dodatnim jest chora? Podaj wynik w procentach (zaokrąglij do 0,1). "
                 "Format: `P(chora|+) = <liczba>%`."),
         max_tokens=550,
         evaluator=lambda t, _=(""): _bayes(t),
         expect="≈16,7% — 0,0099 / (0,0099 + 0,0495). Fałszywe alarmy dominują przy niskiej chorobowości.")
]


def fill() -> None:
    register(_T)
