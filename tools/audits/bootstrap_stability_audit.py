"""Opt-in ocena wrażliwości ogólnego bootstrapu na ustalone seedy.

Nie jest oceną przewagi, autentyczności, nominalnego pokrycia ani mocy.
Nie zmienia danych, rankingu ani produkcyjnego seedu reportera.
"""
from __future__ import annotations

from localbench.v3.reporter import _delta_ci, _records_with_diagnostics

_MAX_DRAWS = 2_000_000
_MAX_PAIRS = 4000
_NOTE = (
    "Wynik dotyczy tylko zadanego zakresu seedów i budżetu replik, nie gwarantuje "
    "stabilności dla innych seedów ani poprawności CI, mocy lub przewagi. "
    "Nie wybiera seedu i nie zmienia rankingu. Domyślnie używa 1200 replik "
    "i seedów 0–7, a reporter ogólny 2400 replik i seed 17. "
    "Statystyki mogą ujawniać dane."
)


def _incomplete(reason: str, **extra: object) -> dict:
    return {"status": "niepelne_dane", "powod": reason, "uwaga": _NOTE, **extra}


def audit_bootstrap_stability(document: object, model_a: object, model_b: object,
                              *, n_seeds: int = 8, reps: int = 1200) -> dict:
    """Powtarza ogólne CI dla seedów 0..n_seeds-1, na tych samych parach.

    Uwaga: nawet identyczna decyzja dla wszystkich sprawdzonych seedów nie
    weryfikuje pokrycia ani odporności na zależność i selekcję danych.
    """
    if type(n_seeds) is not int or not 2 <= n_seeds <= 20 or type(reps) is not int or not 100 <= reps <= 4000:
        return _incomplete("niepoprawny_budzet")
    if type(model_a) is not str or type(model_b) is not str or not model_a or not model_b or model_a == model_b:
        return _incomplete("niepoprawna_para")
    if type(document) is not dict or type(document.get("models")) is not list:
        return _incomplete("niepoprawne_modele")
    candidates = document["models"]
    names = []
    for model in candidates:
        if type(model) is not dict or type(model.get("name")) is not str or not model["name"]:
            return _incomplete("niepoprawne_modele")
        quality = model.get("quality")
        if type(quality) is not dict or type(quality.get("tasks")) is not list:
            return _incomplete("niepoprawne_modele")
        names.append(model["name"])
    if len(names) != len(set(names)) or model_a not in names or model_b not in names:
        return _incomplete("niepoprawna_para")
    first, second = candidates[names.index(model_a)], candidates[names.index(model_b)]
    ra, da = _records_with_diagnostics(first)
    rb, db = _records_with_diagnostics(second)
    common = sorted(set(ra) & set(rb))
    keys = [key for key in common if int(ra[key]["level"]) == int(rb[key]["level"])]
    n = len(keys)
    diag = {"pary": n, "tylko_a": len(set(ra) - set(rb)), "tylko_b": len(set(rb) - set(ra)),
            "rozne_poziomy": len(common) - n,
            "bledne_rekordy_a": da["bledne_rekordy"], "bledne_rekordy_b": db["bledne_rekordy"],
            "duplikaty_klucze_a": da["duplikaty_klucze"], "duplikaty_klucze_b": db["duplikaty_klucze"],
            "bledy_a": da["rekordy_error"], "bledy_b": db["rekordy_error"]}
    if n < 2:
        return _incomplete("mniej_niz_dwie_pary", **diag)
    if n > _MAX_PAIRS or n * n_seeds * reps > _MAX_DRAWS:
        return _incomplete("przekroczony_budzet", **diag)
    pairs = [(ra[key], rb[key]) for key in keys]
    samples = [_delta_ci(pairs, reps=reps, seed=seed, alpha=.05) for seed in range(n_seeds)]
    lower = [s["ci"][0] for s in samples]
    upper = [s["ci"][1] for s in samples]
    allowed = sum(bool(s["publishable"]) for s in samples)
    return {"status": "ograniczony", "powod": None, **diag,
            "seedy": n_seeds, "repliki_bootstrap": reps,
            "dopuszczone": allowed, "niedopuszczone": n_seeds - allowed,
            "zakres_dolnych_ci": [min(lower), max(lower)],
            "zakres_gornych_ci": [min(upper), max(upper)],
            "uwaga": _NOTE}
