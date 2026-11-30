"""Diagnostyka samooceny oddzielona od rankingu i od kalibracji panelowej.

To NIE jest kalibracja ani raport z niezależnego cross-grade. Starsze rekordy
mogą błędnie deklarować `calibration_eligible=True`, bo przed masked-v2 jawnie
podawały sędziemu role odpowiedzi. Nie traktujemy tej deklaracji jako dowodu.
"""
from __future__ import annotations
from pathlib import Path
from typing import Any


def calibration_diagnostics(results: dict) -> dict:
    rows: list[dict[str, Any]] = []
    for model in results.get("models") or []:
        if not isinstance(model, dict):
            continue
        quality = model.get("quality")
        tasks = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(tasks, list):
            continue
        records = [r for r in tasks if isinstance(r, dict)
                   and (r.get("self_grade_pct") is not None
                        or r.get("self_grade_error") or r.get("self_grade_raw"))]
        if not records:
            continue
        rows.append({
            "model": str(model.get("name") or "?"),
            "proby": len(records),
            "bramka_heurystyczna_ok": sum(r.get("self_grade_gate_ok") is True for r in records),
            "potwierdzony_erase": sum(r.get("self_grade_context_cleared") is True
                                      and r.get("self_grade_kv_isolation") == "server_side"
                                      and r.get("self_grade_protocol") == "masked-v2"
                                      for r in records),
            "client_only": sum(r.get("self_grade_kv_isolation") == "client_only" for r in records),
            "izolacja_nieznana": sum(
                r.get("self_grade_kv_isolation") != "client_only" and not (
                    r.get("self_grade_context_cleared") is True
                    and r.get("self_grade_kv_isolation") == "server_side"
                    and r.get("self_grade_protocol") == "masked-v2") for r in records),
            "masked_v2": sum(r.get("self_grade_protocol") == "masked-v2" for r in records),
            "skala_niejednoznaczna": sum(r.get("self_grade_scale_ambiguous") is True for r in records),
            "deklaracje_eligible_niezweryfikowane": sum(r.get("self_grade_calibration_eligible") is True
                                                   for r in records),
            # Brak implementacji niezależnego cross-grade: nawet stara True
            # nie jest wystarczającą przesłanką do kwalifikacji.
            "kwalifikowane_do_kalibracji": 0,
        })
    return {"dostepne": bool(rows), "modele": rows,
            "calibration_status": "uncalibrated", "panel_used": False,
            "waga_w_rankingu": 0.0,
            "ograniczenie": "brak niezależnego cross-grade; self_bias to proxy; "
                            "masked-v2 nie dowodzi ślepienia po treści; "
                            "potwierdzony_erase to historyczna nazwa licznika deklaracji "
                            "w rekordach, bez niezależnej weryfikacji erase"}


def calibration_diagnostics_markdown(results: dict) -> str:
    r = calibration_diagnostics(results)
    if not r["dostepne"]:
        return ""
    lines = [
        "### 1c. Diagnostyka samooceny — nie kalibracja", "",
        "Bramka to test heurystyczny, nie potwierdzenie niezależnego cross-grade. "
        "Do kalibracji nie kwalifikujemy żadnego rekordu; starsze deklaracje "
        "`eligible=True` nie są dowodem poprawnego procesu; dawne `server_side` "
        "traktujemy jako niezweryfikowane.", "",
        "Deklarowany erase liczy zapisane jednocześnie `context_cleared=True`, "
        "`server_side` i `masked-v2`; jest tylko deklaracją w rekordzie i "
        "nie jest niezależnym potwierdzeniem usunięcia pamięci serwera. "
        "Historyczny klucz JSON `potwierdzony_erase` zachowano dla zgodności, "
        "mimo że oznacza ten licznik deklaracji.", "",
        "| Model | Próby | Bramka OK | Deklarowany erase | Client-only | KV nieznane | Skala 0–1 niejednoznaczna | Deklarowane eligible | Do kalibracji |" ,
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m in r["modele"]:
        lines.append(f"| {m['model']} | {m['proby']} | {m['bramka_heurystyczna_ok']} | "
                     f"{m['potwierdzony_erase']} | {m['client_only']} | {m['izolacja_nieznana']} | "
                     f"{m['skala_niejednoznaczna']} | {m['deklaracje_eligible_niezweryfikowane']} | 0 |")
    lines += ["", "`self_bias` to proxy: różnica ocen różnych odpowiedzi, "
              "nie niezależny pomiar self-serving bias. `masked-v2` ukrywa etykiety, "
              "ale treść może zdradzać rolę; panel nie jest użyty.", ""]
    return "\n".join(lines)


def write_calibration_diagnostics(results: dict, path: str | Path) -> Path:
    """Jawny eksport osobnego pliku; nigdy nie modyfikuje wyników wejściowych."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(calibration_diagnostics_markdown(results), encoding="utf-8")
    return output
