"""Wąska diagnostyka deklaracji surowego checkpointu, bez wpływu na scoring.

Nie weryfikuje autentyczności, wykonania, aktualności ani poprawności pomiaru.
Zwraca tylko liczebności i stałe kody, nie nazwy modelu/klucze/treści zadań.
Nie jest to anonimizacja plików źródłowych ani innych logów.
"""
from __future__ import annotations

from localbench.runspec import STANY, state_for_record

_MAX_COUNT = 10_000_000


def _count(value: object) -> bool:
    return type(value) is int and 0 <= value <= _MAX_COUNT


def audit_checkpoint(document: object) -> dict:
    """Porównuje wybrane deklaracje checkpointu, nie rekonstruuje historii."""
    signals: list[str] = []
    missing: list[str] = []
    result = {
        "status": "niepelne_dane", "sygnaly": signals, "brak_danych": missing,
        "total": None, "zapisano": None, "planowane": None, "rekordy": None,
        "bez_bledu": None, "brak_flagi_bledu": None, "bez_rekordu": None,
        "proporcja_bez_bledu_do_planu_pct": None,
        "uwaga": ("Rekord bez flagi error liczony jak error=false w scorerze; "
                  "brak flagi nie dowodzi powodzenia. To nie dowod wykonania, "
                  "aktualnosci ani autentycznosci; proporcja nie jest score. "
                  "Brak sygnalow nie potwierdza kompletnosci ani bezpieczenstwa."),
    }
    if not isinstance(document, dict):
        missing.append("brak_obiektu")
        return result
    total, saved = document.get("total"), document.get("zapisano")
    if _count(total):
        result["total"] = total
    else:
        missing.append("nieznany_total")
    if _count(saved):
        result["zapisano"] = saved
    else:
        missing.append("nieznane_zapisano")

    plan = document.get("planned_keys")
    plan_ok = isinstance(plan, list) and all(type(k) is str and k for k in plan)
    plan_set = set(plan) if plan_ok else None
    if not plan_ok:
        missing.append("niepoprawny_plan")
    elif len(plan_set) != len(plan):
        signals.append("duplikaty_planu")
        plan_ok = False
    else:
        result["planowane"] = len(plan)
        if _count(total) and total != len(plan):
            signals.append("total_vs_plan")

    records = document.get("tasks")
    records_list = isinstance(records, list)
    if records_list:
        result["rekordy"] = len(records)
        if _count(saved) and saved != len(records):
            signals.append("zapisano_vs_rekordy")
    else:
        missing.append("brak_listy_rekordow")
    records_ok = records_list and all(isinstance(r, dict) and type(r.get("key")) is str
                                      and bool(r["key"]) for r in records)
    if records_list and not records_ok:
        missing.append("niepoprawne_rekordy")
    keys = [r["key"] for r in records] if records_ok else []
    keyset = set(keys)
    if records_ok and len(keyset) != len(keys):
        signals.append("duplikaty_rekordow")
        records_ok = False
    errors_ok = records_ok and all("error" not in r or type(r["error"]) is bool for r in records)
    if records_ok and not errors_ok:
        missing.append("nieznane_flagi_bledow")
    if errors_ok:
        result["brak_flagi_bledu"] = sum("error" not in r for r in records)
        result["bez_bledu"] = sum("error" not in r or r["error"] is False for r in records)
    if plan_ok and records_ok:
        if keyset - plan_set:
            signals.append("rekordy_poza_planem")
        result["bez_rekordu"] = len(plan_set - keyset)
        if errors_ok and not (keyset - plan_set) and plan:
            result["proporcja_bez_bledu_do_planu_pct"] = round(
                100 * result["bez_bledu"] / len(plan), 2)

    states = document.get("states")
    states_ok = isinstance(states, dict) and all(type(k) is str and k and
                type(v) is str and v in STANY for k, v in states.items())
    if not states_ok:
        missing.append("niepoprawne_stany")
    elif plan_ok and set(states) != plan_set:
        missing.append("stany_niezgodne_z_planem")
        states_ok = False
    if states_ok and records_ok and errors_ok:
        # state_for_record wykonuje str(detail): dopuszczamy tylko zwykle teksty.
        details_ok = all(type(r.get("detail", "")) is str and
                         type(r.get("_infra", "")) is str for r in records)
        if not details_ok:
            missing.append("niepoprawne_szczegoly_stanu")
        elif any(k not in states for k in keys):
            missing.append("brak_stanu_rekordu")
        else:
            if any(states[r["key"]] != state_for_record(r) for r in records):
                signals.append("stan_vs_rekord")
            if any(v in ("scored", "error", "skipped") and k not in keyset
                   for k, v in states.items()):
                signals.append("stan_koncowy_bez_rekordu")
    result["status"] = "sygnaly" if signals else "niepelne_dane" if missing else "ograniczony"
    return result
