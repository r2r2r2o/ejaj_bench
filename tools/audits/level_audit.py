"""Opt-in liczniki poziomów w pliku wynikowym; nie koryguje i nie rankuje.

Typ poziomu nie potwierdza jego zgodności z planem, poprawności score,
autentyczności, ukończenia ani rzeczywistego wykonania zadania. Bez kluczy,
nazw, tekstów odpowiedzi i innych wrażliwych pól w wyniku.
"""
from __future__ import annotations

import math
from typing import Any
from localbench.scoring import weight_factor

_CATEGORIES = (
    "brak", "null", "bool", "inny_typ", "liczba_calkowita_w_zakresie",
    "tekst_calkowity_w_zakresie", "liczba_ulamkowa", "tekst_numeryczny_nie_int",
    "tekst_nienumeryczny", "niefinitywny", "poza_zakresem",
)
_VALID = frozenset({"liczba_calkowita_w_zakresie", "tekst_calkowity_w_zakresie"})
_NOTE = (
    "Audytuje wyłącznie typ i zakres zapisanego poziomu, nie jego zgodność "
    "z planem, ukończenie, poprawność score, kompletność, autentyczność ani "
    "bezpieczeństwo. Poziom_v3_poprawny dotyczy samego pola przy założeniu "
    "poprawnych klucza i score; nie gwarantuje przyjęcia całego rekordu. "
    "Sygnal error jest interpretowany jako truthy, a jego brak nie dowodzi sukcesu."
)


def _category(record: dict) -> str:
    if "level" not in record:
        return "brak"
    value = record["level"]
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "liczba_calkowita_w_zakresie" if 1 <= value <= 6 else "poza_zakresem"
    if isinstance(value, float):
        if not math.isfinite(value):
            return "niefinitywny"
        if not value.is_integer():
            return "liczba_ulamkowa"
        return "liczba_calkowita_w_zakresie" if 1 <= value <= 6 else "poza_zakresem"
    if isinstance(value, str):
        try:
            integer = int(value)
        except (ValueError, OverflowError):
            try:
                number = float(value)
            except (TypeError, ValueError, OverflowError):
                return "tekst_nienumeryczny"
            return "tekst_numeryczny_nie_int" if math.isfinite(number) else "niefinitywny"
        if not 1 <= integer <= 6:
            return "poza_zakresem"
        try:
            return ("tekst_calkowity_w_zakresie" if float(value) == integer
                    else "tekst_numeryczny_nie_int")
        except (ValueError, TypeError, OverflowError):
            return "tekst_numeryczny_nie_int"
    return "inny_typ"


def _v3_level_valid(value: Any) -> bool:
    """Ta sama konwersja co reporter v3, wyłącznie pola level."""
    if isinstance(value, bool):
        return False
    try:
        level = int(value)
        return 1 <= level <= 6 and float(value) == level
    except (TypeError, ValueError, OverflowError):
        return False


def _legacy_weight_raises(value: Any) -> bool:
    """Nie imputuje wagi; wykrywa wyjątek dla danych podstawowych JSON."""
    try:
        weight_factor(value)
        return False
    except (ValueError, TypeError, OverflowError):
        return True


def audit_level_quality(document: Any) -> dict[str, Any]:
    """Zwraca tylko liczniki, nie mutuje danych wejściowych."""
    categories = {label: dict.fromkeys(_CATEGORIES, 0)
                  for label in ("bez_sygnalu_bledu", "z_sygnalem_bledu")}
    signals = {"modele": 0, "modele_nieobiektowe": 0, "modele_bez_listy_tasks": 0,
               "puste_listy_tasks": 0, "rekordy_nieobiektowe": 0,
               "rekordy_obiektowe": 0, "rekordy_error": 0,
               "poziom_v3_poprawny": 0, "poziom_v3_niepoprawny": 0,
               "weight_factor_wyjatek": 0}
    result = {"status": "niepelne_dane", "niepelne_dane": True,
              "sygnaly": signals, "poziom": categories, "ograniczenie": _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return result
    models = document["models"]
    signals["modele"] = len(models)
    incomplete = not models
    for model in models:
        if not isinstance(model, dict):
            signals["modele_nieobiektowe"] += 1
            incomplete = True
            continue
        quality = model.get("quality")
        records = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(records, list):
            signals["modele_bez_listy_tasks"] += 1
            incomplete = True
            continue
        if not records:
            signals["puste_listy_tasks"] += 1
            incomplete = True
        for record in records:
            if not isinstance(record, dict):
                signals["rekordy_nieobiektowe"] += 1
                incomplete = True
                continue
            signals["rekordy_obiektowe"] += 1
            error = bool(record.get("error"))
            signals["rekordy_error"] += int(error)
            category = _category(record)
            categories["z_sygnalem_bledu" if error else "bez_sygnalu_bledu"][category] += 1
            valid = _v3_level_valid(record.get("level"))
            signals["poziom_v3_poprawny" if valid else "poziom_v3_niepoprawny"] += 1
            signals["weight_factor_wyjatek"] += int(_legacy_weight_raises(record.get("level")))
    warnings = (signals["rekordy_error"] or
                any(count for group in categories.values() for category, count in group.items()
                    if category not in _VALID))
    result["niepelne_dane"] = bool(incomplete)
    result["status"] = ("ostrzezenia" if warnings else "niepelne_dane" if incomplete
                        else "brak_wykrytych_ostrzezen")
    return result
