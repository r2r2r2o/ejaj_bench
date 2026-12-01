"""Opt-in spójność wybranych pól by_domain/by_level z rekordami jakości.

Nie sprawdza poprawności ocen, kluczy, planu, pochodzenia ani rankingu.
Nie modyfikuje danych wejściowych ani produkcyjnych mechanizmów scoringu.
"""
from __future__ import annotations

import math
from typing import Any

from localbench.scoring import effective_score, weight_factor

_MAX_MODELS = 128
_MAX_RECORDS = 50_000
_MAX_GROUPS = 50_000
_NOTE = (
    "Porównano tylko pola score, max, pct i count w by_domain/by_level "
    "z aktywnymi rekordami o ścisłych typach, według bieżącego scorera. "
    "Domeny są domenami z pliku, nie grupami kompetencji. Nie sprawdzono "
    "kluczy, duplikatów, planu, pochodzenia, poprawności oceny, innych pól, "
    "rankingu ani izolacji; brak sygnałów nie dowodzi ich poprawności. "
    "Wynik zawiera tylko liczniki, ale liczności mogą ujawniać informacje."
)


def _number(value: Any, upper: float | None = None) -> bool:
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and value >= 0 and (upper is None or value <= upper)
    except OverflowError:
        return False


def audit_quality_groups(document: Any) -> dict[str, Any]:
    """Agregaty sygnałów, a nie weryfikacja jakości, pochodzenia czy planu."""
    names = ('modele', 'modele_nieobiektowe', 'modele_bez_tasks', 'bez_aktywnych',
             'rekordy_nieobiektowe', 'rekordy_niewspierane', 'nieporownane_modele',
             'brak_mapy', 'bledna_mapa', 'brak_grupy', 'nadmiar_grupy',
             'bledna_grupa', 'brak_pola', 'bledne_pola', 'rozne_pola')
    counts = dict.fromkeys(names, 0)
    result = {'status': 'niepelne_dane', 'niepelne_dane': True,
              'liczniki': counts, 'uwaga': _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get('models'), list):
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
        if not isinstance(q, dict) or not isinstance(q.get('tasks'), list):
            counts['modele_bez_tasks'] += 1
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        records = q['tasks']
        if len(records) > _MAX_RECORDS:
            raise ValueError('limit rekordow')
        groups: dict[str, dict[str, dict[str, Any]]] = {'by_domain': {}, 'by_level': {}}
        usable = True
        active = 0
        for record in records:
            if not isinstance(record, dict):
                counts['rekordy_nieobiektowe'] += 1
                usable = False
                continue
            error = record.get('error', False)
            if type(error) is not bool:
                counts['rekordy_niewspierane'] += 1
                usable = False
                continue
            if error:
                continue
            domain, level, score = record.get('domain'), record.get('level'), record.get('score')
            if (not isinstance(domain, str) or not domain or type(level) is not int
                    or not 1 <= level <= 6 or not _number(score, 1)):
                counts['rekordy_niewspierane'] += 1
                usable = False
                continue
            active += 1
            for map_name, key in (('by_domain', domain), ('by_level', str(level))):
                group = groups[map_name].setdefault(key, {'score': 0.0, 'max': 0.0, 'count': 0})
                group['score'] += effective_score(score, level)
                group['max'] += weight_factor(level)
                group['count'] += 1
        if not usable:
            counts['nieporownane_modele'] += 1
            incomplete = True
            continue
        if not active:
            counts['bez_aktywnych'] += 1
            incomplete = True
        for map_name, expected in groups.items():
            for group in expected.values():
                group['pct'] = round(100.0 * group['score'] / group['max'], 2)
            if map_name not in q:
                counts['brak_mapy'] += 1
                incomplete = True
                continue
            observed = q[map_name]
            if not isinstance(observed, dict):
                counts['bledna_mapa'] += 1
                incomplete = True
                continue
            if len(observed) > _MAX_GROUPS:
                raise ValueError('limit grup')
            keys, actual = set(expected), set(observed)
            counts['brak_grupy'] += len(keys - actual)
            counts['nadmiar_grupy'] += len(actual - keys)
            for key in keys & actual:
                group = observed[key]
                if not isinstance(group, dict):
                    counts['bledna_grupa'] += 1
                    incomplete = True
                    continue
                for field in ('score', 'max', 'pct', 'count'):
                    if field not in group:
                        counts['brak_pola'] += 1
                        incomplete = True
                        continue
                    value = group[field]
                    valid = (type(value) is int and 0 <= value <= _MAX_RECORDS) if field == 'count' else _number(value, 100 if field == 'pct' else None)
                    if not valid:
                        counts['bledne_pola'] += 1
                    elif value != expected[key][field]:
                        counts['rozne_pola'] += 1
    signal = any(counts[x] for x in ('brak_grupy', 'nadmiar_grupy', 'bledne_pola', 'rozne_pola'))
    result['niepelne_dane'] = bool(incomplete)
    result['status'] = 'sygnaly' if signal else 'niepelne_dane' if incomplete else 'ograniczony'
    return result
