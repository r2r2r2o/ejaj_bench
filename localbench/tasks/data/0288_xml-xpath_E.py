"""xml-xpath — XPath: wybór węzłów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _xpath(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "")
    checks = {
        "book": "book" in body,
        "genre=scifi": "genre='scifi'" in body.lower() or 'genre="scifi"' in body,
        "rok > 1960": "year>1960" in body or "1960<year" in body,
        "title": body.lower().rstrip(".`'\"").endswith("title"),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="xml-xpath", domain="xml", difficulty=2, lang="pl",
        title="XPath: wybór węzłów",
        prompt=(
            "Masz dokument XML:\n"
            "```xml\n<library><book id=\"1\" genre=\"scifi\"><title>Dune</title><year>1965</year></book>\n"
            "<book id=\"2\" genre=\"fantasy\"><title>Hobbit</title><year>1937</year></book>\n"
            "<book id=\"3\" genre=\"scifi\"><title>Solaris</title><year>1961</year></book></library>\n```\n"
            "Napisz wyrażenie **XPath** zwracające tytuły książek gatunku `scifi` wydanych po 1960.\n"
            "Format: `XPath: <wyrażenie>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _xpath(text),
        expect="//book[@genre='scifi' and year>1960]/title",
    )
]


def fill() -> None:
    register(_T)
