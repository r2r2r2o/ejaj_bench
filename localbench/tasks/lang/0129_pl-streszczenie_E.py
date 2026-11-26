"""pl-streszczenie — Streszczenie ze ścisłym limitem

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_summary(text: str) -> tuple[float, str]:
    words = re.findall(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż0-9]+", text or "")
    n = len(words)
    body = (text or "").lower()
    has_city = "białymstok" in body or "bialymstok" in body
    has_topic = "czyst" in body and ("transport" in body or "stref" in body)
    if n > 20:
        return 0.0, f"{n} słów (limit 20)"
    if n == 0:
        return 0.0, "pusta odpowiedź"
    return (0.5 * has_city + 0.5 * has_topic), f"{n} słów, miasto={has_city}, temat={has_topic}"

_T: list[Task] = [
    Task(
        key="pl-streszczenie", domain="polski", difficulty=2,
        title="Streszczenie ze ścisłym limitem",
        prompt=(
            "Streszcz poniższy tekst w maksymalnie 20 słowach. Zwróć tylko streszczenie.\n\n"
            "„Od 1 stycznia 2027 roku w Białymstoku zacznie obowiązywać strefa czystego transportu, "
            "obejmująca ścisłe centrum miasta. Wjazd do niej będą miały wyłącznie pojazdy elektryczne, "
            "wodorowe oraz te spełniające najnowsze normy emisji spalin. Mieszkańcy będą mogli do końca "
            "2027 roku wykupić tańsze abonamenty, a przedsiębiorcy dostaną dodatkowe pół roku na "
            "dostosowanie flot. Miasto planuje też rozbudowę sieci stacji ładowania oraz buspasów.”"
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_summary(text),
        expect="Od 2027 r. w Białymstoku strefa czystego transportu ograniczy wjazd do centrum.",
    )
]


def fill() -> None:
    register(_T)
