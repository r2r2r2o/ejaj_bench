"""Opt-in porównanie deklaracji grup RunSpec z bieżącym rejestrem.

To nie dowód historycznego wykonania, autentyczności ani pochodzenia wyniku.
"""
from __future__ import annotations
from typing import Any
from localbench.tasks import get_task
from localbench.v3.classification import CAPABILITY_GROUPS, capability_group
from localbench.v3.runspec_pair_audit import audit_runspec_pair

_NOTE = ("Porównanie deklaracji z rejestrem tego procesu nie dowodzi rzeczywistego "
         "wykonania, autentyczności ani pochodzenia jakiegokolwiek wyniku. "
         "Nie sprawdza treści, evaluatorów, score, środowiska ani całego schematu.")


def audit_runspec_groups(spec: Any) -> dict[str, Any]:
    """Agregaty bez wartości/kluczy z wejścia; dane nie są modyfikowane."""
    if audit_runspec_pair(spec, spec)["status"] == "nieznany":
        return {"status": "nieznany", "powod": "niepoprawny RunSpec", "zastrzezenie": _NOTE}
    counts = {"zadania_planu": len(spec["planned_keys"]), "brak_deklaracji": 0,
              "nieznana_deklarowana_grupa": 0, "nieznany_klucz_lub_blad": 0,
              "nieznana_biezaca_grupa": 0, "inne_domeny": 0, "inne_grupy": 0}
    group_names = {name for name, _ in CAPABILITY_GROUPS}
    for key in spec["planned_keys"]:
        v3 = spec["prompts"][key]["v3"]
        domain, group = v3.get("domain"), v3.get("capability_group")
        domain_known = isinstance(domain, str) and bool(domain.strip())
        group_string = isinstance(group, str) and bool(group.strip())
        if not domain_known or not group_string:
            counts["brak_deklaracji"] += 1
        group_known = group_string and group in group_names
        if group_string and not group_known:
            counts["nieznana_deklarowana_grupa"] += 1
        try:
            task = get_task(key)
        except (KeyError, ValueError, TypeError):
            task = None
        if task is None:
            counts["nieznany_klucz_lub_blad"] += 1
            continue
        current_domain = str(getattr(task, "domain", "") or "")
        current_group = capability_group(current_domain)
        if current_group == "nieznana":
            counts["nieznana_biezaca_grupa"] += 1
        if domain_known and domain != current_domain:
            counts["inne_domeny"] += 1
        if group_known and current_group != "nieznana" and group != current_group:
            counts["inne_grupy"] += 1
    incomplete = any(counts[k] for k in ("brak_deklaracji", "nieznana_deklarowana_grupa",
                                          "nieznany_klucz_lub_blad", "nieznana_biezaca_grupa"))
    different = counts["inne_domeny"] or counts["inne_grupy"]
    return {"status": "roznice" if different else "niepelne_dane" if incomplete else "zgodne_deklaracje",
            "niepelne_dane": bool(incomplete), "liczniki": counts, "zastrzezenie": _NOTE}
