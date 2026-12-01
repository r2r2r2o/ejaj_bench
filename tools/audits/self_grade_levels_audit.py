"""Opt-in porównanie samooceny per poziom z aktualnym scorerem.

Nie dowodzi poprawności poziomu zadania, pochodzenia, wykonania ani izolacji.
Nie modyfikuje danych lub score; zwraca jedynie zbiorcze liczniki.
"""
from __future__ import annotations

import math
from typing import Any
from localbench.scoring import self_grade_by_level

_MAX_MODELS = 128
_MAX_RECORDS = 50_000
_NOTE = (
    "Porównanie deklaracji per poziom z obecnym scorerem nie dowodzi "
    "poprawności poziomów, kompletności planu, pochodzenia, wykonania, "
    "izolacji, kalibracji, score ani rankingu. To nie anonimizacja wejścia; "
    "liczności mogą ujawniać informacje."
)


def _count_ok(value: Any) -> bool:
    return type(value) is int and 0 <= value <= _MAX_RECORDS


def _pct_ok(value: Any) -> bool:
    if value is None:
        return True
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and 0 <= value <= 100
    except OverflowError:
        return False


def audit_self_grade_levels(document: Any) -> dict[str, Any]:
    """Sprawdza tylko siedem pól per poziom przy zwykłych poziomach 1–6."""
    fields = ("modele", "modele_nieobiektowe", "modele_bez_rekordow",
              "modele_bez_aktywnych_rekordow",
              "modele_z_nieobiektowym_rekordem", "modele_niepoprawne_poziomy",
              "brak_mapy", "bledna_mapa", "brak_grupy", "nadmiar_grupy",
              "bledna_grupa", "brak_pola", "bledny_typ_pola", "rozne_pola")
    counts = dict.fromkeys(fields, 0)
    result = {"status": "niepelne_dane", "niepelne_dane": True,
              "liczniki": counts, "uwaga": _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return result
    models = document["models"]
    if len(models) > _MAX_MODELS:
        raise ValueError("limit modeli")
    counts["modele"] = len(models)
    incomplete = not models
    schemas = {
        "self_grade_by_level": (("count", "count", _count_ok),
                                ("numeric_count", "numeric_count", _count_ok),
                                ("pct", "pct", _pct_ok),
                                ("mean_pct", "mean_pct", _pct_ok)),
        "by_level": (("self_grade_count", "count", _count_ok),
                     ("self_grade_pct", "pct", _pct_ok),
                     ("self_grade_mean_pct", "mean_pct", _pct_ok)),
    }
    for model in models:
        if not isinstance(model, dict):
            counts["modele_nieobiektowe"] += 1
            incomplete = True
            continue
        q = model.get("quality")
        if not isinstance(q, dict) or not isinstance(q.get("tasks"), list):
            counts["modele_bez_rekordow"] += 1
            incomplete = True
            continue
        records = q["tasks"]
        if len(records) > _MAX_RECORDS:
            raise ValueError("limit rekordow")
        if any(not isinstance(record, dict) for record in records):
            counts["modele_z_nieobiektowym_rekordem"] += 1
            incomplete = True
            continue
        # Przy pustej liście lub samych błędach nie ma ani jednej grupy do
        # porównania; nadal sprawdzamy mapy, aby zgłosić ewentualny nadmiar.
        if not any(not r.get("error") for r in records):
            counts["modele_bez_aktywnych_rekordow"] += 1
            incomplete = True
        # Pomięte rekordy nie są częścią żadnej z grup scorera.
        if any(type(r.get("level")) is not int or not 1 <= r["level"] <= 6
               for r in records if not r.get("error")):
            counts["modele_niepoprawne_poziomy"] += 1
            incomplete = True
            continue
        expected = self_grade_by_level(records)
        keys = set(expected)
        for map_name, spec in schemas.items():
            if map_name not in q:
                counts["brak_mapy"] += 1
                incomplete = True
                continue
            observed = q[map_name]
            if not isinstance(observed, dict):
                counts["bledna_mapa"] += 1
                incomplete = True
                continue
            observed_keys = set(observed)
            counts["brak_grupy"] += len(keys - observed_keys)
            counts["nadmiar_grupy"] += len(observed_keys - keys)
            for key in keys & observed_keys:
                group = observed[key]
                if not isinstance(group, dict):
                    counts["bledna_grupa"] += 1
                    incomplete = True
                    continue
                for field, ref_field, validator in spec:
                    if field not in group:
                        counts["brak_pola"] += 1
                        incomplete = True
                    elif not validator(group[field]):
                        counts["bledny_typ_pola"] += 1
                        incomplete = True
                    elif group[field] != expected[key][ref_field]:
                        counts["rozne_pola"] += 1
    has_signal = any(counts[k] for k in ("brak_grupy", "nadmiar_grupy", "rozne_pola"))
    result["niepelne_dane"] = bool(incomplete)
    result["status"] = "sygnaly" if has_signal else "niepelne_dane" if incomplete else "ograniczony"
    return result
