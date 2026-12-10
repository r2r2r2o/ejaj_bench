"""Odczytowa kontrola wybranych deklaracji: wynik vs. jeden RunSpec.

Zgodność deklaracji nie dowodzi pochodzenia, autentyczności, wykonania,
poprawności score, poprawności stanu, a nawet pełnej walidacji schematu.
"""
from __future__ import annotations

from collections import Counter
from typing import Any
from .runspec_pair_audit import audit_runspec_pair

_NOTE = ("Zgodność deklaracji nie dowodzi pochodzenia, autentyczności ani wykonania; "
         "nie waliduje score, states, pozostałych pól rekordu ani całego schematu. "
         "Prawidłowy własny hash planu nie jest podpisem. Brak error nie dowodzi sukcesu.")


def _int_level(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    try:
        level = int(value)
        return level if 1 <= level <= 6 and float(value) == level else None
    except (TypeError, ValueError, OverflowError):
        return None


def audit_runspec_result(spec: Any, document: Any, *, model_index: int | None = None) -> dict[str, Any]:
    """Zwraca agregaty bez identyfikatorów; nie modyfikuje danych."""
    if audit_runspec_pair(spec, spec)["status"] == "nieznany":
        return {"status": "nieznany", "powod": "niepoprawny RunSpec", "zastrzezenie": _NOTE}
    keys = spec["planned_keys"]
    for key in keys:
        value = spec["prompts"][key]["v3"].get("level")
        if type(value) is not int or not 1 <= value <= 6:
            return {"status": "nieznany", "powod": "niepoprawne poziomy RunSpec", "zastrzezenie": _NOTE}
    counts = {"braki_deklaracji": 0, "rozne_deklaracje": 0, "duplikaty_planu": 0,
              "kolejnosc_lub_zawartosc_planu_rozna": 0, "niepoprawne_rekordy": 0,
              "duplikaty_rekordow": 0, "rekordy_poza_planem": 0,
              "brakujace_zadania": 0, "brak_lub_niepoprawny_poziom": 0,
              "poziom_inny_niz_plan": 0, "rekordy_error": 0}
    result = {"status": "niepelne_dane", "niepelne_dane": True,
              "liczniki": counts, "zastrzezenie": _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return result
    models = document["models"]
    if model_index is None:
        if len(models) != 1:
            return result
        model_index = 0
    if type(model_index) is not int or not 0 <= model_index < len(models):
        return result
    model = models[model_index]
    quality = model.get("quality") if isinstance(model, dict) else None
    if not isinstance(quality, dict):
        return result

    def compare(value: Any, expected: Any, expected_type: type) -> None:
        if type(value) is not expected_type or (expected_type is str and not value.strip()):
            counts["braki_deklaracji"] += 1
        elif value != expected:
            counts["rozne_deklaracje"] += 1

    compare(model.get("name"), spec["model"]["name"], str)
    compare(quality.get("run_spec_id"), spec["spec_id"], str)
    ref = quality.get("run_spec_ref")
    if isinstance(ref, dict):
        # schema_version 3: referencja nosi tożsamość ZESTAWU UŻYTEGO
        # (`plan_set_*`) oraz POCHODZENIE rejestru (`registry_*`). Dawniej
        # jedno pole `tasks_set_label` znaczyło „globalny skrót katalogu",
        # przez co przebieg rdzenia z niezmienionym planem, ale z ruchu
        # eksperymentów, wyglądał na inny pomiar.
        expected = {"run_spec_id": spec["spec_id"], "schema_version": spec["schema_version"],
                    "planned_count": len(keys),
                    "plan_set_label": spec["scoring"]["plan_set_label"],
                    "plan_set_hash": spec["scoring"]["plan_set_hash"],
                    "grader_version": spec["scoring"]["grader_version"]}
        etykieta = (spec.get("registry") or {}).get("set_label")
        if isinstance(etykieta, str) and etykieta.strip():
            expected["registry_set_label"] = etykieta
        for field, value in expected.items():
            compare(ref.get(field), value, type(value))
    else:
        counts["braki_deklaracji"] += 6
    plan = quality.get("planned_keys")
    if not isinstance(plan, list) or not all(isinstance(k, str) and k for k in plan):
        counts["braki_deklaracji"] += 1
    else:
        counts["duplikaty_planu"] = len(plan) - len(set(plan))
        counts["kolejnosc_lub_zawartosc_planu_rozna"] = int(plan != keys)
    records = quality.get("tasks")
    if not isinstance(records, list):
        counts["braki_deklaracji"] += 1
    else:
        valid = [r for r in records if isinstance(r, dict) and isinstance(r.get("key"), str) and r["key"]]
        counts["niepoprawne_rekordy"] = len(records) - len(valid)
        frequencies = Counter(r["key"] for r in valid)
        counts["duplikaty_rekordow"] = sum(n-1 for n in frequencies.values())
        planned = set(keys)
        counts["rekordy_poza_planem"] = sum(n for key, n in frequencies.items() if key not in planned)
        counts["brakujace_zadania"] = len(planned - frequencies.keys())
        for record in valid:
            level = _int_level(record.get("level"))
            if level is None:
                counts["brak_lub_niepoprawny_poziom"] += 1
            elif record["key"] in planned and level != spec["prompts"][record["key"]]["v3"]["level"]:
                counts["poziom_inny_niz_plan"] += 1
            counts["rekordy_error"] += int(bool(record.get("error")))
    incomplete = any(counts[k] for k in ("braki_deklaracji", "niepoprawne_rekordy", "brakujace_zadania",
                                          "brak_lub_niepoprawny_poziom", "rekordy_error"))
    different = any(counts[k] for k in ("rozne_deklaracje", "duplikaty_planu",
                                        "kolejnosc_lub_zawartosc_planu_rozna", "duplikaty_rekordow",
                                        "rekordy_poza_planem", "poziom_inny_niz_plan"))
    result["niepelne_dane"] = bool(incomplete)
    result["status"] = "roznice" if different else "niepelne_dane" if incomplete else "zgodne_deklaracje"
    return result
