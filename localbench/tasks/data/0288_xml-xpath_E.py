# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-xpath
# verifier_kind=consistency
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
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

_REFERENCE = "XPath: //book[@genre='scifi' and year>1960]/title"

_T: list[Task] = [
    Task(
        key="xml-xpath", domain="xml", level=2, lang="pl",
        title="XPath: wybór węzłów",
        prompt=(
            "Masz dokument XML:\n"
            "```xml\n<library><book id=\"1\" genre=\"scifi\"><title>Dune</title><year>1965</year></book>\n"
            "<book id=\"2\" genre=\"fantasy\"><title>Hobbit</title><year>1937</year></book>\n"
            "<book id=\"3\" genre=\"scifi\"><title>Solaris</title><year>1961</year></book></library>\n```\n"
            "Napisz wyrażenie **XPath** zwracające elementy `<title>` książek gatunku `scifi` "
            "wydanych po 1960. Węzłem kontekstu jest element `<library>`.\n"
            "Podaj jeden wiersz bez ogrodzeń: `XPath: <wyrażenie>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _xpath(text),
        expect=_REFERENCE,
        solution=_REFERENCE,
    )
]


def fill() -> None:
    register(_T)
