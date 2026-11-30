#!/usr/bin/env python3
"""Diagnostyka spójności metadanych wyniku, bez modyfikowania pliku lub rankingu.

Ostrzeżenia to tropy do ręcznej oceny, także dla artefaktów historycznych;
brak ostrzeżeń NIE dowodzi poprawności, kompletności ani autentyczności źródła.
Błędy odczytu nie wypisują ścieżki ani kluczy JSON; udany raport nadal zawiera
nazwy modeli i przykładowe klucze zadań, nie jest więc redakcją sekretów.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from localbench.runspec import state_for_record  # noqa: E402


class _DuplicateKeyError(ValueError):
    pass


def _unique_object(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise _DuplicateKeyError("duplikat klucza JSON")
        result[k] = v
    return result


def audit(document: object) -> dict:
    """Nie interpretuje braków jako fałszu i nie odtwarza brakującej historii."""
    note = ("Diagnostyka nie sprawdza tożsamości, hasha RunSpec, kompletności "
            "ani autentyczności; brak ostrzeżeń nie oznacza poprawności.")
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return {"status": "nieznany", "powod": "brak listy models", "uwaga": note}
    models = document["models"]
    if not models:
        return {"status": "nieznany", "powod": "pusta lista models", "uwaga": note}
    names = [m.get("name") for m in models if isinstance(m, dict) and isinstance(m.get("name"), str) and m["name"]]
    duplicate_names = sorted(k for k, n in Counter(names).items() if n > 1)
    entries = []
    for idx, model in enumerate(models):
        issues, unknown = [], []
        result = {"indeks": idx, "nazwa": model.get("name") if isinstance(model, dict) else None,
                  "ostrzezenia": issues, "brak_danych": unknown}
        entries.append(result)
        if not isinstance(model, dict) or not isinstance(model.get("quality"), dict):
            unknown.append("brak obiektu quality")
            continue
        q = model["quality"]
        if not isinstance(model.get("name"), str) or not model["name"]:
            unknown.append("brak nazwy modelu")
        tasks = q.get("tasks")
        if not isinstance(tasks, list):
            unknown.append("brak listy quality.tasks")
            continue
        valid = [r for r in tasks if isinstance(r, dict) and isinstance(r.get("key"), str) and r["key"]]
        if len(valid) != len(tasks):
            issues.append({"kod": "niepoprawne_rekordy", "liczba": len(tasks)-len(valid)})
        counts = Counter(r["key"] for r in valid)
        duplicates = sorted(k for k, n in counts.items() if n > 1)
        if duplicates:
            issues.append({"kod": "duplikaty_zadan", "liczba": len(duplicates), "przyklady": duplicates[:20]})
        keys = set(counts)
        plan = q.get("planned_keys")
        plan_valid = isinstance(plan, list) and all(isinstance(x, str) and x for x in plan)
        if plan_valid:
            if len(set(plan)) != len(plan):
                issues.append({"kod": "duplikaty_planu", "liczba": len(plan)-len(set(plan))})
            extras = sorted(keys-set(plan))
            if extras:
                issues.append({"kod": "rekordy_poza_planem", "liczba": len(extras), "przyklady": extras[:20]})
            expected = q.get("expected_tasks")
            if isinstance(expected, int) and not isinstance(expected, bool) and expected != len(plan):
                issues.append({"kod": "licznik_vs_plan", "expected_tasks": expected, "plan": len(plan)})
        else:
            unknown.append("brak poprawnej listy planned_keys")
        states = q.get("states")
        if isinstance(states, dict):
            mismatch = []
            for r in valid:
                k = r["key"]
                # Duplikat oznacza brak jednoznacznego stanu rekordu.
                if counts[k] == 1 and k in states and states[k] != state_for_record(r):
                    mismatch.append(k)
            if mismatch:
                issues.append({"kod": "stan_vs_rekord", "liczba": len(mismatch), "przyklady": sorted(mismatch)[:20]})
            missing = sorted(keys-set(states))
            if missing:
                issues.append({"kod": "brak_stanu_rekordu", "liczba": len(missing), "przyklady": missing[:20]})
        else:
            unknown.append("brak obiektu states")
        cancelled = q.get("aborted_keys")
        if isinstance(cancelled, list) and all(isinstance(x, str) for x in cancelled):
            both = sorted(keys & set(cancelled))
            if both:
                issues.append({"kod": "anulowany_i_zapisany", "liczba": len(both), "przyklady": both[:20],
                               "uwaga": "lista może obejmować tylko pierwsze 50 kluczy"})
        elif cancelled is not None:
            unknown.append("niepoprawna lista aborted_keys")
        elif isinstance(q.get("aborted_tasks"), int) and q["aborted_tasks"] > 0:
            unknown.append("brak listy aborted_keys mimo licznika anulowań")
        expected = q.get("expected_tasks")
        coverage = q.get("coverage_pct")
        if (len(valid)==len(tasks) and not duplicates and isinstance(expected,int)
                and not isinstance(expected,bool) and expected>0
                and isinstance(coverage,(int,float)) and not isinstance(coverage,bool)
                and 0 <= coverage <= 100 and math.isfinite(coverage)):
            answered = sum(not r.get("error") for r in valid)
            # Dzielenie całkowitych nie wymusza konwersji ogromnego mianownika
            # do float; uszkodzony licznik nie może wyłożyć diagnostyki.
            calculated = round((100*answered)/expected,2)
            if abs(coverage-calculated)>0.011:
                issues.append({"kod": "pokrycie_vs_rekordy", "zapisane": coverage, "obliczone_z_licznika": calculated})
        else:
            unknown.append("nie można porównać pokrycia z licznikiem i rekordami")
        if not q.get("run_spec_id"):
            unknown.append("brak run_spec_id")
    has_issues = bool(duplicate_names or any(x["ostrzezenia"] for x in entries))
    incomplete = any(x["brak_danych"] for x in entries)
    status = "ostrzezenia" if has_issues else "niepelne_dane" if incomplete else "bez_wykrytych_ostrzezen"
    return {"status": status, "duplikaty_nazw": duplicate_names, "modele": entries, "uwaga": note}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plik", type=Path, help="jawny wynik bench-*.json (nie plik RunSpec)")
    args = parser.parse_args()
    try:
        with args.plik.open(encoding="utf-8") as handle:
            doc = json.load(handle, object_pairs_hook=_unique_object)
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        # Sam typ przyczyny, bez wyjątku mogącego zawierać ścieżkę lub klucz.
        if isinstance(exc, _DuplicateKeyError):
            reason = "duplikat klucza JSON"
        elif isinstance(exc, RecursionError):
            reason = "przekroczono glebokosc JSON"
        elif isinstance(exc, UnicodeError):
            reason = "niepoprawne kodowanie"
        elif isinstance(exc, OSError):
            reason = "nie mozna odczytac pliku"
        else:
            reason = "niepoprawny JSON"
        print(json.dumps({"status":"nieznany", "powod":reason}, ensure_ascii=False))
        return 2
    result = audit(doc)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return {"bez_wykrytych_ostrzezen":0,"ostrzezenia":1}.get(result["status"],2)


if __name__ == "__main__":
    raise SystemExit(main())
