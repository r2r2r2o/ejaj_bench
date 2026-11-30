# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-podstawy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""wzorce-podstawy — Wzorce projektowe: trzy grupy i po dwa przykłady (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _gof_groups(text: str, _reference: str = "") -> tuple[float, str]:
    """Liczy różne wzorce w sekcji właściwej rodziny; to analiza statyczna."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    labels = list(re.finditer(r"\b(kreacyjn\w*|tworcz\w*|creational|strukturaln\w*|structural|behawioraln\w*|behavioral)\b", body))
    patterns = {
        "kreacyj": [r"singleton", r"abstract\s+factory|fabryk\w*\s+abstrakcyjn\w*", r"factory\s+method|metod\w*\s+fabrykuj\w*", r"builder|budownicz\w*", r"prototype|prototyp\w*"],
        "struktural": [r"adapter", r"decorator|dekorator", r"facade|fasad\w*", r"proxy|pelnomocnik", r"composite|kompozyt", r"bridge|most", r"flyweight|pylek"],
        "behawioral": [r"observer|obserwator", r"strategy|strategi\w*", r"command|polecenie", r"state|stan\b", r"template\s+method|metod\w*\s+szablonow\w*", r"chain\s+of\s+responsibility|lancuch\w*\s+odpowiedzialnosc\w*", r"iterator", r"mediator", r"memento|pamiatk\w*", r"visitor|odwiedzajacy", r"interpreter"]
    }
    found = {key: set() for key in patterns}
    for i, label in enumerate(labels):
        word = label.group()
        group = ("kreacyj" if word.startswith(("kreacyj", "tworcz", "creational")) else
                 "struktural" if word.startswith(("struktural", "structural")) else "behawioral")
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        section = body[label.end():end]
        for n, pattern in enumerate(patterns[group]):
            if re.search(r"\b(?:" + pattern + r")\b", section):
                found[group].add(n)
    score = sum(min(len(items), 2) for items in found.values()) / 6
    return round(score, 2), "liczba wzorców: " + ", ".join(f"{key}={len(items)}" for key, items in found.items())

_T: list[Task] = [
    Task(key="wzorce-podstawy", domain="wzorce", kind="text", level=1,
             tags=["statyczna"],
             title="Wzorce projektowe: trzy grupy i po dwa przykłady (banalne)",
             prompt=("Podziel wzorce projektowe GoF na trzy grupy i podaj po dwa przykłady wzorców "
                     "z każdej grupy."),
             max_tokens=600,
             evaluator=_gof_groups,
             expect="Kreacyjne (Singleton, Factory Method, Builder, Prototype, Abstract Factory), "
                    "strukturalne (Adapter, Decorator, Facade, Proxy, Composite), behawioralne "
                    "(Observer, Strategy, Command, State, Template Method).",
             solution="Kreacyjne: Singleton, Factory Method, Builder. Strukturalne: Adapter, "
                      "Decorator, Facade. Behawioralne: Observer, Strategy, Command.")
]


def fill() -> None:
    register(_T)
