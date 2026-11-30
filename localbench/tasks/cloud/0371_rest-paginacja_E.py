# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-paginacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""rest-paginacja — REST: paginacja i nagłówki

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _paginacja(text: str) -> tuple[float, str]:
    """F0490: rozpoznaje nazwy parametrów zapytania osobno od pól odpowiedzi."""
    from localbench.util import fold_diacritics

    low = fold_diacritics((text or "").replace("`", "")).lower()
    name = r"[a-z_][a-z0-9_-]*"
    sep = r"(?:\s*,\s*(?:(?:i|oraz|and)\s+)?|[ \t]+(?:i|oraz|and)[ \t]+)"
    param_list = rf"{name}(?:{sep}{name})*"
    params = set()
    for names in re.findall(
        rf"\b(?:parametr(?:y)?(?:[ \t]+(?:zapytania|wejsciowe|query|url))?\s*[:=]\s*"
        rf"|parametry(?:[ \t]+zapytania)?[ \t]+to[ \t]+"
        rf"|klient[ \t]+(?:wysyla|przesyla|przekazuje|podaje)[ \t]+)({param_list})\b",
        low,
    ):
        params.update(re.split(sep, names))
    for query in re.findall(rf"\?({name}=[^\s<>;\[\]()]+)", low):
        params.update(re.findall(rf"(?:^|&)({name})=", query))
    response_fields = set()
    for names in re.findall(
        rf"\b(?:pole[ \t]+(?:w[ \t]+)?odpowiedzi|w[ \t]+(?:tresci[ \t]+)?odpowiedzi"
        rf"|odpowiedz\s*:|odpowiedz[ \t]+(?:zawiera|zwraca)|serwer[ \t]+zwraca)\s*:?\s*"
        rf"(?!nie\b)"
        rf"(?:(?:zwroc|zwracaj|zwraca|umiesc|przekaz)[ \t]+)?"
        rf"(?:pol[ea][ \t]+)?({param_list})\b",
        low,
    ):
        response_fields.update(re.split(sep, names))
    noise = {"get", "null", "pole", "pola", "zwroc", "zwracaj", "zwraca"}
    response_fields -= noise
    # Nazwa pola może też być parametrem (np. cursor używany w obie strony),
    # ale tylko jeśli została niezależnie nazwana w kontekście zapytania.
    params -= noise
    checks = {
        "metoda kursorowa": "kursor" in low or "keyset" in low,
        "uzasadnienie": any(k in low for k in ("duplikat", "pomini", "przesun", "przesuw")),
        "pole odpowiedzi": bool(response_fields),
        f"2 parametry ({sorted(params)})": len(params) >= 2,
    }
    score = sum(checks.values()) / len(checks)
    if len(params) < 2 or not response_fields:
        score = min(score, 0.5)  # prompt wymaga nazw po obu stronach interfejsu
    return round(score, 2), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="rest-paginacja", domain="rest", level=2, lang="pl",
        title="REST: paginacja i nagłówki",
        prompt=(
            "Zaprojektuj stronicowanie dla `GET /items` obejmującego milion rekordów, które są "
            "dodawane i usuwane podczas przeglądania. Uzasadnij wybór metody, podaj nazwy parametrów "
            "zapytania oraz pole zwracane w treści odpowiedzi. Maksymalnie 4 zdania."
        ),
        max_tokens=400,
        evaluator=lambda text, _r=(""): _paginacja(text),
        expect="""Użyj paginacji kursorowej (keyset): zamiast offset stosuj kursor oparty na kluczu sortowania, bo offset przy zmieniających się danych powoduje duplikaty i pominięcia. Parametry: `limit` i `cursor`; w odpowiedzi zwróć `next_cursor` (null na końcu).""", solution=("Użyj paginacji kursorowej (keyset): zamiast offset stosuj kursor oparty na kluczu sortowania, "
                  "bo offset przy zmieniających się danych powoduje duplikaty i pominięcia. Parametry: `limit` i "
                  "`cursor`; w odpowiedzi zwróć `next_cursor` (null na końcu)."),
    )
]


def fill() -> None:
    register(_T)
