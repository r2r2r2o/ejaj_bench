"""Porównanie zapisanych RunSpec: sygnały różnic, nie decyzja rankingowa.

Dokumenty muszą same przejść kontrolę hash i podstawową kontrolę struktury;
nie weryfikujemy historii, autentyczności ani powiązania z plikami wyników.
"""
from __future__ import annotations

import json
from typing import Any

from localbench.runspec import verify_runspec_integrity

_MAX_TASKS = 50000
_PROMPT_FIELDS = frozenset({"system", "user", "max_tokens", "temperature", "seed", "stop", "json_schema", "v3"})
_SCORING_FIELDS = frozenset({"task_count", "interface_version", "content_hash", "rubric_hash", "set_hash", "set_label", "grader_version"})
_SETTINGS_FIELDS = frozenset({"v3_protocol", "v3_interface_version", "v3_calibration_status",
                              "v3_self_grade_protocol", "v3_parallel_policy", "concurrency",
                              "shuffle", "shuffle_seed", "seed", "max_tokens_cap", "cs_compile",
                              "reset_context_per_task", "execution_mode", "unsafe_override"})
_NOTE = (
    "Brak wykrytych różnic nie dowodzi porównywalności, autentyczności, "
    "powiązania z wynikami, rzeczywistego wykonania ani identycznego stanu serwerów. "
    "Pomijamy niehashowane states; model porównano opisowo. Różnice mogą być "
    "nieistotne, wymagają oceny człowieka; JSON nie opisuje wszystkich warunków. "
    "Wynik automatycznej detekcji endpointu nie jest częścią obecnego RunSpec; "
    "równe plany nie poświadczają tej samej ścieżki transportu."
)


def _canonical(value: Any) -> str:
    """Rozróżnia bool/liczbę i 1/1.0; nie drukuje wartości z wejścia."""
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(",", ":"))


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _sha256(value: Any) -> bool:
    return (isinstance(value, str) and len(value) == 64
            and all(ch in "0123456789abcdef" for ch in value))


def _critical_values_valid(document: dict) -> bool:
    """Tylko jawne niezbędne typy; nie jest to pełna walidacja schematu."""
    scoring, settings, model = document["scoring"], document["settings"], document["model"]
    if not _nonempty_string(document["app_version"]) or not _nonempty_string(model.get("name")):
        return False
    if type(scoring["task_count"]) is not int or scoring["task_count"] <= 0:
        return False
    if not all(_nonempty_string(scoring[k]) for k in ("interface_version", "set_label", "grader_version")):
        return False
    if not all(_sha256(scoring[k]) for k in ("content_hash", "rubric_hash", "set_hash")):
        return False
    strings = ("v3_protocol", "v3_interface_version", "v3_calibration_status",
               "v3_self_grade_protocol", "v3_parallel_policy", "execution_mode")
    if not all(_nonempty_string(settings[k]) for k in strings):
        return False
    if settings["v3_protocol"] not in {"two-channel-default", "legacy-single-channel"}:
        return False
    if settings["v3_interface_version"] != scoring["interface_version"]:
        return False
    if any(type(settings[k]) is not int or settings[k] <= 0 for k in ("concurrency", "max_tokens_cap")):
        return False
    if any(type(settings[k]) is not bool for k in ("shuffle", "cs_compile", "reset_context_per_task", "unsafe_override")):
        return False
    if any(settings[k] is not None and type(settings[k]) is not int for k in ("seed", "shuffle_seed")):
        return False
    for key in document["planned_keys"]:
        prompt = document["prompts"][key]
        if not isinstance(prompt["system"], str) or not isinstance(prompt["user"], str):
            return False
        if type(prompt["max_tokens"]) is not int or prompt["max_tokens"] <= 0:
            return False
        v3 = prompt["v3"]
        if (not isinstance(v3, dict) or v3.get("key") != key
                or v3.get("interface_version") != scoring["interface_version"]):
            return False
    return True


def _validated(document: Any) -> bool:
    if not isinstance(document, dict) or verify_runspec_integrity(document).get("status") != "zgodny":
        return False
    plan, prompts = document["planned_keys"], document["prompts"]
    if (not 1 <= len(plan) <= _MAX_TASKS
            or not all(isinstance(k, str) and k for k in plan)
            or len(set(plan)) != len(plan) or set(plan) != set(prompts)):
        return False
    if not all(isinstance(prompts[k], dict) and _PROMPT_FIELDS <= prompts[k].keys() for k in plan):
        return False
    scoring, settings = document["scoring"], document["settings"]
    if not (_SCORING_FIELDS <= scoring.keys() and _SETTINGS_FIELDS <= settings.keys()):
        return False
    if not _critical_values_valid(document):
        return False
    # Odrzucamy niekanoniczne wartości także poza chronionym rdzeniem, nawet
    # jeśli states nie są porównywane; API może otrzymać obiekt spoza JSON.
    _canonical(document)
    return True


def audit_runspec_pair(a: Any, b: Any) -> dict[str, Any]:
    """Nie mutuje wejścia; nie wypisuje jego wartości, kluczy ani ścieżek."""
    try:
        if not _validated(a) or not _validated(b):
            return {"status": "nieznany", "powod": "niepoprawny, niespojny lub niepelny RunSpec",
                    "zastrzezenie": _NOTE}
        ka, kb = set(a["planned_keys"]), set(b["planned_keys"])
        shared = ka & kb
        changes = {
            "wersja_aplikacji": _canonical(a["app_version"]) != _canonical(b["app_version"]),
            "scoring": _canonical(a["scoring"]) != _canonical(b["scoring"]),
            "ustawienia": _canonical(a["settings"]) != _canonical(b["settings"]),
            "kolejnosc_planu": _canonical(a["planned_keys"]) != _canonical(b["planned_keys"]),
            "tylko_a": len(ka - kb), "tylko_b": len(kb - ka),
            "inne_prompty_wspolne": sum(_canonical(a["prompts"][k]) != _canonical(b["prompts"][k])
                                         for k in shared),
            "model": _canonical(a["model"]) != _canonical(b["model"]),
        }
        changes["pozostale"] = any(v for k, v in changes.items() if k != "model")
        return {"status": "roznice" if changes["pozostale"] else "brak_wykrytych_roznic",
                "wspolne_zadania": len(shared), "roznice": changes, "zastrzezenie": _NOTE}
    except (TypeError, ValueError, OverflowError, UnicodeError, RecursionError):
        return {"status": "nieznany", "powod": "niepoprawny, niespojny lub niepelny RunSpec",
                "zastrzezenie": _NOTE}
