"""Ograniczony, nieinwazyjny podgląd kolizji w jednomodelowym resume.

To nie weryfikacja tożsamości przebiegu ani symulator komendy. Nie wywołuje
resume ani scorerów; nie zapisuje i nie ujawnia nazw, kluczy lub odpowiedzi.
"""
from __future__ import annotations

import math
from typing import Any

_MAX_FILES = 9
_MAX_RECORDS = 50_000
_NOTE = (
    "Tylko pliki z jednym modelem o identycznej nazwie i ograniczoną strukturą; "
    "nie jest to pełny symulator resume. Nie sprawdza RunSpec, planu, metadanych, "
    "pochodzenia ani tego, czy rzeczywiste resume się powiedzie. Ścisły score "
    "to liczba niebędąca bool, skończona i w [0,1]; nie ocenia semantyki. "
    "Dane wejściowe nie są modyfikowane, a liczniki mogą być wrażliwe."
)


def _incomplete(reason: str) -> dict[str, Any]:
    return {"status": "niepelne_dane", "powod": reason, "uwaga": _NOTE}


def _score_category(row: dict[str, Any]) -> str:
    if "score" not in row:
        return "brak"
    value = row["score"]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "niepoprawny"
    try:
        value = float(value)
    except (OverflowError, ValueError):
        return "niepoprawny"
    return "poprawny" if math.isfinite(value) and 0 <= value <= 1 else "niepoprawny"


def audit_resume_collisions(documents: Any) -> dict[str, Any]:
    """Zlicza skutki wyboru rekordów bez oceny ich treści; nie modyfikuje wejść."""
    if not isinstance(documents, list) or not 2 <= len(documents) <= _MAX_FILES:
        return _incomplete("liczba_plikow")
    validated: list[list[dict[str, Any]]] = []
    name: str | None = None
    total = 0
    for document in documents:
        if not isinstance(document, dict) or not isinstance(document.get("models"), list) or len(document["models"]) != 1:
            return _incomplete("struktura_modelu")
        model = document["models"][0]
        if not isinstance(model, dict) or not isinstance(model.get("name"), str) or not model["name"]:
            return _incomplete("struktura_modelu")
        if name is None:
            name = model["name"]
        elif name != model["name"]:
            return _incomplete("rozne_nazwy")
        quality = model.get("quality")
        tasks = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(tasks, list):
            return _incomplete("struktura_zadan")
        total += len(tasks)
        if total > _MAX_RECORDS:
            return _incomplete("limit_rekordow")
        seen: set[str] = set()
        for row in tasks:
            if not isinstance(row, dict):
                return _incomplete("struktura_rekordu")
            key = row.get("key")
            if not isinstance(key, str) or not key or key in seen:
                return _incomplete("klucze")
            if "error" in row and type(row["error"]) is not bool:
                return _incomplete("typ_error")
            seen.add(key)
        validated.append(tasks)
    current = {row["key"]: row for row in validated[0]}
    counts = dict.fromkeys((
        "baza_rekordy", "latki_rekordy", "nowy_klucz", "kolizje", "zastapiono_blad",
        "utrzymano_bez_bledu_wobec_bez_bledu", "utrzymano_bez_bledu_wobec_bledu",
        "utrzymano_blad_wobec_bledu", "zastapiono_blad_brak_score",
        "zastapiono_blad_niepoprawny_score", "wynik_rekordy", "wynik_error",
        "wynik_brak_flagi_error", "wynik_brak_score_bez_bledu",
        "wynik_niepoprawny_score_bez_bledu"), 0)
    counts["baza_rekordy"] = len(validated[0])
    for patch in validated[1:]:
        counts["latki_rekordy"] += len(patch)
        for row in patch:
            key = row["key"]
            if key not in current:
                current[key] = row
                counts["nowy_klucz"] += 1
                continue
            counts["kolizje"] += 1
            old_error, new_error = bool(current[key].get("error")), bool(row.get("error"))
            if old_error and not new_error:
                current[key] = row
                counts["zastapiono_blad"] += 1
                category = _score_category(row)
                if category == "brak":
                    counts["zastapiono_blad_brak_score"] += 1
                elif category == "niepoprawny":
                    counts["zastapiono_blad_niepoprawny_score"] += 1
            elif old_error:
                counts["utrzymano_blad_wobec_bledu"] += 1
            elif new_error:
                counts["utrzymano_bez_bledu_wobec_bledu"] += 1
            else:
                counts["utrzymano_bez_bledu_wobec_bez_bledu"] += 1
    counts["wynik_rekordy"] = len(current)
    for row in current.values():
        counts["wynik_brak_flagi_error"] += int("error" not in row)
        if row.get("error"):
            counts["wynik_error"] += 1
            continue
        category = _score_category(row)
        if category == "brak":
            counts["wynik_brak_score_bez_bledu"] += 1
        elif category == "niepoprawny":
            counts["wynik_niepoprawny_score_bez_bledu"] += 1
    return {"status": "ograniczony", "powod": None, "liczniki": counts, "uwaga": _NOTE}
