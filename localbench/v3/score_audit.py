"""Nieinwazyjna diagnostyka zapisanych score; nie waliduje jakości benchmarku.

Tylko łączne liczniki, bez publikacji kluczy, nazw, odpowiedzi i błędów.
Nie modyfikuje wejścia, scorerów, rankingu ani istniejących reporterów.
"""
from __future__ import annotations

from collections import Counter
import math
from typing import Any

_CATEGORIES = ("brak", "null", "bool", "inny_typ", "tekst_nienumeryczny",
               "niefinitywny", "poza_zakresem", "liczba_w_zakresie",
               "tekst_float_w_zakresie", "tekst_przecinek_w_zakresie")
_NOTE = ("Brak wykrytych ostrzeżeń nie dowodzi poprawności ani kompletności danych, "
         "autentyczności, jakości score, niezależności ani bezpieczeństwa. "
         "Brak sygnału error nie dowodzi prawidłowego pomiaru; plany, semantyka "
         "odpowiedzi oraz inne pola nie są weryfikowane.")


def _empty_counts() -> dict[str, int]:
    return dict.fromkeys(_CATEGORIES, 0)


def _score_category(record: dict[str, Any]) -> str:
    if "score" not in record:
        return "brak"
    value = record["score"]
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "bool"
    if not isinstance(value, (int, float, str)):
        return "inny_typ"
    kind = "tekst_float_w_zakresie" if isinstance(value, str) else "liczba_w_zakresie"
    try:
        number = float(value)
    except (ValueError, TypeError):
        if not isinstance(value, str):
            return "inny_typ"
        try:
            number = float(value.replace(",", "."))
        except (ValueError, TypeError, OverflowError):
            return "tekst_nienumeryczny"
        kind = "tekst_przecinek_w_zakresie"
    except OverflowError:
        return "poza_zakresem"
    if not math.isfinite(number):
        return "niefinitywny"
    if not 0 <= number <= 1:
        return "poza_zakresem"
    return kind


def audit_score_quality(document: Any) -> dict[str, Any]:
    """Zlicza klasy syntaktyczne; niczego nie dopowiada o brakującym planie."""
    stats = {"bez_sygnalu_bledu": _empty_counts(), "z_sygnalem_bledu": _empty_counts()}
    signals = {"modele": 0, "modele_nieobiektowe": 0, "modele_bez_listy_tasks": 0,
               "puste_listy_tasks": 0, "rekordy_nieobiektowe": 0, "rekordy_obiektowe": 0,
               "rekordy_error": 0, "bledne_klucze": 0, "duplikaty_klucze": 0,
               "pominiecia_bez_error": 0}
    result = {"status": "niepelne_dane", "niepelne_dane": True, "sygnaly": signals,
              "score": stats, "ograniczenie": _NOTE}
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
        tasks = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(tasks, list):
            signals["modele_bez_listy_tasks"] += 1
            incomplete = True
            continue
        if not tasks:
            signals["puste_listy_tasks"] += 1
            incomplete = True
        keys: Counter[str] = Counter()
        for record in tasks:
            if not isinstance(record, dict):
                signals["rekordy_nieobiektowe"] += 1
                incomplete = True
                continue
            signals["rekordy_obiektowe"] += 1
            key = record.get("key")
            if isinstance(key, str) and key:
                keys[key] += 1
            else:
                signals["bledne_klucze"] += 1
            has_error = bool(record.get("error"))
            signals["rekordy_error"] += int(has_error)
            counts = stats["z_sygnalem_bledu" if has_error else "bez_sygnalu_bledu"]
            counts[_score_category(record)] += 1
            detail = record.get("detail")
            if not has_error and isinstance(detail, str) and (
                    detail.startswith("POMINIĘTO") or "INFRASTRUKTURA" in detail[:80]):
                signals["pominiecia_bez_error"] += 1
        signals["duplikaty_klucze"] += sum(n > 1 for n in keys.values())
    clean_categories = {"liczba_w_zakresie", "tekst_float_w_zakresie"}
    warnings = (any(count for category, count in stats["bez_sygnalu_bledu"].items()
                    if category not in clean_categories)
                or signals["rekordy_error"] or signals["bledne_klucze"]
                or signals["duplikaty_klucze"] or signals["pominiecia_bez_error"])
    result["niepelne_dane"] = bool(incomplete)
    result["status"] = ("ostrzezenia" if warnings else "niepelne_dane" if incomplete
                        else "brak_wykrytych_ostrzezen")
    return result
