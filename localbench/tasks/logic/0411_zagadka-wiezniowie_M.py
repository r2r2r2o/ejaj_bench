"""zagadka-wiezniowie — Zagadka: kolor kapelusza

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_hats(text: str) -> tuple[float, str]:
    from localbench.static_eval import must_have
    conclusion = ["nie da się ustalić", "nie da sie ustalic", "nie zawsze", "nie można ustalić", "nie mozna ustalic", "nie da się jednoznacznie"]
    if not any(x in (text or "").lower() for x in conclusion):
        return 0.0, "brak wniosku o niejednoznaczności"
    return must_have([conclusion, ["biały", "bialy", "białe", "biale"],
                      ["czarny", "czarne", "czarnych"]])(text)

_T: list[Task] = [
    Task(
        key="zagadka-wiezniowie", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: kolor kapelusza",
        prompt=(
            "Trzej więźniowie w rzędzie mają kapelusze: A widzi B i C, B widzi C, C nie widzi nikogo. "
            "Kapelusze są 2 czarne i 3 białe. Po kolei (C pytany pierwszy) każdy mówi, czy zna swój kolor. "
            "C mówi 'nie wiem', B mówi 'nie wiem'. Czy A zawsze może ustalić swój kolor? Wyjaśnij."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_hats(text),
        expect="A: nie da się zawsze ustalić; przy dwóch czarnych kapeluszach A wie, że ma biały.",
    )
]


def fill() -> None:
    register(_T)
