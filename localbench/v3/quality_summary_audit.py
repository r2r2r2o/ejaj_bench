"""Opt-in spójność wybranych deklaracji jakości; nie audytuje poprawności ocen.

Nie jest walidacją pochodzenia, planu, kluczy, odpowiedzi, rankingu ani izolacji.
Nie zmienia wejścia ani zachowania produkcyjnego scorera/reportera.
"""
from __future__ import annotations

import math
from typing import Any

from localbench.scoring import effective_score, weight_factor

_MAX_MODELS = 128
_MAX_RECORDS = 50_000
_NOTE = (
    "Porównano wyłącznie deklaracje score, max i pct z rekordami przy ścisłych "
    "typach i bieżącym scorerze; coverage_pct sprawdzono tylko jako typ i zakres. "
    "Nie sprawdzono planu, kluczy, duplikatów, pochodzenia, semantyki, rankingu "
    "ani poprawności pomiaru. Brak sygnałów nie potwierdza tych własności. "
    "Agregaty mogą ujawniać liczebności. Puste lub niewspierane dane są niepełne."
)


def _number(value: Any, lower: float, upper: float | None = None) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and value >= lower and (upper is None or value <= upper)
    except OverflowError:
        return False


def audit_quality_summary(document: Any) -> dict[str, Any]:
    """Zwraca jedynie agregaty; dane spoza konserwatywnego zakresu to niepełność."""
    names = ("modele", "modele_nieobiektowe", "modele_bez_tasks",
             "modele_bez_aktywnych", "rekordy_nieobiektowe", "rekordy_niewspierane",
             "nieporownane_modele", "brak_deklaracji", "bledne_deklaracje",
             "score_wieksze_od_max", "rozne_score", "rozne_max", "rozne_pct")
    counts = dict.fromkeys(names, 0)
    result = {"status": "niepelne_dane", "niepelne_dane": True,
              "liczniki": counts, "uwaga": _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return result
    models = document['models']
    if len(models) > _MAX_MODELS:
        raise ValueError('limit modeli')
    counts['modele'] = len(models)
    incomplete = not models
    for model in models:
        if not isinstance(model, dict):
            counts['modele_nieobiektowe'] += 1
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        q = model.get('quality')
        if not isinstance(q, dict):
            counts['modele_bez_tasks'] += 1
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        valid_declarations: dict[str, bool] = {}
        for field, upper in (('score', None), ('max', None), ('pct', 100), ('coverage_pct', 100)):
            if field not in q:
                counts['brak_deklaracji'] += 1
                incomplete = True
                valid_declarations[field] = False
            elif not _number(q[field], 0, upper):
                counts['bledne_deklaracje'] += 1
                valid_declarations[field] = False
            else:
                valid_declarations[field] = True
        if valid_declarations['score'] and valid_declarations['max'] and q['score'] > q['max']:
            counts['score_wieksze_od_max'] += 1
        records = q.get('tasks')
        if not isinstance(records, list):
            counts['modele_bez_tasks'] += 1
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        if len(records) > _MAX_RECORDS:
            raise ValueError('limit rekordow')
        usable = True
        active: list[dict] = []
        for rec in records:
            if not isinstance(rec, dict):
                counts['rekordy_nieobiektowe'] += 1
                usable = False
                continue
            error = rec.get('error', False)
            if type(error) is not bool:
                counts['rekordy_niewspierane'] += 1
                usable = False
                continue
            if error:
                continue
            if (type(rec.get('level')) is not int or not 1 <= rec['level'] <= 6
                    or not _number(rec.get('score'), 0, 1)):
                counts['rekordy_niewspierane'] += 1
                usable = False
                continue
            active.append(rec)
        if not active and usable:
            counts['modele_bez_aktywnych'] += 1
            incomplete = True
        if not usable:
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        points = sum(effective_score(r['score'], r['level']) for r in active)
        maximum = sum(weight_factor(r['level']) for r in active)
        expected = {'score': round(points, 3), 'max': round(maximum, 3),
                    'pct': round(100.0 * points / maximum, 2) if maximum else 0.0}
        for field, reference in expected.items():
            if valid_declarations[field] and q[field] != reference:
                counts['rozne_' + field] += 1
    warnings = any(counts[x] for x in ('bledne_deklaracje', 'score_wieksze_od_max',
                                       'rozne_score', 'rozne_max', 'rozne_pct'))
    result['niepelne_dane'] = bool(incomplete)
    result['status'] = 'sygnaly' if warnings else 'niepelne_dane' if incomplete else 'ograniczony'
    return result
