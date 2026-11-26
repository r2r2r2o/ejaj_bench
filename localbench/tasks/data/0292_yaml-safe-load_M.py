"""yaml-safe-load — YAML: bezpieczne parsowanie i pułapki

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _yaml_safety(text: str) -> tuple[float, str]:
    # Martwy przy aktywnym attach() (efektywne są grupy z `_internal/grupy_ocena.py`) —
    # synchronizowany z F0486 na wypadek odpięcia.
    body = (text or "").lower()
    checks = {
        "jawny loader": any(k in body for k in ("typeerror", "niejawny", "domyśln", "domysln", "konstruował", "konstruowal")),
        "tylko proste": any(k in body for k in ("tylko proste", "tylko typy", "skalary", "ograniczon")),
        "rozszerzone": any(k in body for k in ("rozszerzone", "timestamp", "full", "więcej typów", "wiecej typow")),
        "wykonanie kodu/obiektów": any(k in body for k in ("obiekt", "wykon", "konstruktor", "arbitraln")),
        "rozwinięcie aliasów": any(k in body for k in ("rozwin", "alias", "wykładnicz", "wykladnicz", "bomba")),
        "limity": any(k in body for k in ("limit", "rozmiar", "głębokoś", "glebokos", "maksymaln", "odrzuc")),
        "pin wersji": any(k in body for k in ("wersji 6", "wersja 6", "pyyaml 6", "szóstej", "szostej", "od 6")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="yaml-safe-load", domain="json", difficulty=3, lang="pl",
        title="YAML: bezpieczne parsowanie i pułapki",
        prompt=(
            # F0486: w PyYAML 6 brak Loader to TypeError — grupy punktują
            # KONKLUZJE (TypeError, tylko-proste, rozszerzone, rozwinięcie,
            # limity, pin wersji), nie terminy z pytania.
            "Masz plik YAML z konfiguracją. W nowszych wersjach PyYAML `yaml.load` wymaga jawnego "
            "parametru — wyjaśnij dlaczego, czym różnią się wbudowane warianty ładowania, oraz jak "
            "zapobiec atakowi typu 'billion laughs'. Maksymalnie 4 zdania."
        ),
        max_tokens=400,
        evaluator=lambda text, _r=(""): _yaml_safety(text),
        expect="yaml.load może tworzyć obiekty Pythona; safe_load = tylko typy; billion laughs = rozwinięcie aliasów",
    )
]


def fill() -> None:
    register(_T)
