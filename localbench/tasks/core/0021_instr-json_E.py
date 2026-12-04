# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-json
# verifier_kind=exec
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1000,"typ":"object","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""instr-json — Ścisły JSON, bez markdownu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import json
from unicodedata import normalize

from localbench.tasks import Task, register

def _is_iron_name(value: str) -> bool:
    return normalize("NFC", value.strip()).casefold() in {"żelazo", "zelazo", "iron"}


def _element_json(text: str) -> tuple[float, str]:
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("powtórzony klucz")
            result[key] = value
        return result
    try:
        data = json.loads((text or '').strip(), object_pairs_hook=unique_keys)
    except (ValueError, TypeError):
        return 0.0, "wymagany poprawny surowy JSON bez tekstu, ogrodzeń i powtórzonych kluczy"
    if not isinstance(data, dict):
        return 0.0, "brak obiektu JSON"
    if set(data.keys()) != {"pierwiastek", "symbol"}:
        return 0.0, f"klucze: {sorted(data.keys())}"
    element, symbol = data["pierwiastek"], data["symbol"]
    if not isinstance(element, str) or not isinstance(symbol, str):
        return 0.0, "wartości obu pól muszą być napisami"
    if element.strip() == "Fe" and _is_iron_name(symbol):
        return 0.0, "nazwa pierwiastka i symbol są zamienione miejscami"
    # Inny błąd treści zachowuje dotychczasowe punkty za poprawną strukturę.
    return (1.0 if _is_iron_name(element) and symbol.strip() == "Fe" else 0.5), f"zawartość: {data}"

_T: list[Task] = [
    Task(
        key="instr-json", domain="instrukcje", level=2,
        title="Ścisły JSON, bez markdownu",
        prompt=(
            "Zwróć WYŁĄCZNIE poprawny JSON (bez bloków markdown) z dokładnie dwoma kluczami: "
            "`\"pierwiastek\"` i `\"symbol\"` dla pierwiastka o liczbie atomowej 26."
        ),
        max_tokens=250, kind="json",
        json_schema={"type": "object", "properties": {"pierwiastek": {"type": "string"}, "symbol": {"type": "string"}},
                     "required": ["pierwiastek", "symbol"]},
        evaluator=lambda text, _r=(""): _element_json(text),
        expect='{"pierwiastek": "żelazo", "symbol": "Fe"}',
    )
]


def fill() -> None:
    register(_T)
