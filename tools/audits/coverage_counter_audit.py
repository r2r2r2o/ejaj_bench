"""Ograniczony audyt deklaracji liczników pokrycia, bez zmiany rankingu.

Nie bada rekordów, kluczy ani planu; zgodność arytmetyczna deklaracji nie jest
potwierdzeniem ich prawdziwości, jakości ocen, porównywalności ani wykonania.
"""
from __future__ import annotations

import math
from typing import Any

_MAX_MODELS = 128
_MAX_COUNT = 10_000_000
_NOTE = (
    "Porównano wyłącznie trzy deklaracje: answered_tasks, expected_tasks i "
    "coverage_pct. Próg 90% ułamka porównano warunkowo na tych licznikach; "
    "rozbieżność nie dowodzi faktycznego błędu rankingu. Jeżeli plik deklaruje "
    "też `coverage_state`, sprawdzamy tylko, czy nie przeczy własnemu procentowi "
    "i własnemu mianownikowi — nie sprawdzamy, czy którykolwiek z nich jest "
    "prawdziwy. Nie sprawdzono rekordów, kluczy, planu, pochodzenia, jakości ani "
    "decyzji winner. Brak sygnałów nie potwierdza ich poprawności. Liczniki mogą "
    "ujawniać informacje."
)


def _count(value: Any) -> bool:
    return type(value) is int and 0 <= value <= _MAX_COUNT


def _percent(value: Any) -> bool:
    return type(value) in (int, float) and 0 <= value <= 100 and math.isfinite(value)


def audit_coverage_counters(document: Any) -> dict[str, Any]:
    """Zbiorczo porównuje deklarowane liczniki i procent, nie zmieniając wejścia."""
    keys = ('modele', 'modele_nieobiektowe', 'modele_bez_quality', 'brak_pol',
            'bledne_pola', 'zerowy_mianownik', 'licznik_wiekszy_od_mianownika',
            'porownane', 'rozne_coverage', 'rozny_prog', 'rozny_prog_po_round',
            'niezgodny_stan')
    counts = dict.fromkeys(keys, 0)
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
            incomplete = True
            continue
        quality = model.get('quality')
        if not isinstance(quality, dict):
            counts['modele_bez_quality'] += 1
            incomplete = True
            continue
        valid = {}
        for name, check in (('answered_tasks', _count), ('expected_tasks', _count),
                            ('coverage_pct', _percent)):
            if name not in quality:
                counts['brak_pol'] += 1
                valid[name] = False
                incomplete = True
            elif not check(quality[name]):
                counts['bledne_pola'] += 1
                valid[name] = False
                incomplete = True
            else:
                valid[name] = True
        # PUNKT 3 KONTRAKTU: deklarowany STAN pokrycia nie moze przeczyc wlasnemu
        # procentowi. Audyt nie ustala, ktora z liczb jest prawdziwa — tylko czy
        # plik nie twierdzi dwoch naraz (np. `pelne` przy 40%). Bez tej linii
        # recznie poprawiony wynik mógłby oglosic pelne pokrycie bez konsekwencji.
        if 'coverage_state' in quality:
            from localbench.pokrycie import stan_pokrycia
            if stan_pokrycia(quality) != quality['coverage_state']:
                counts['niezgodny_stan'] += 1
        if valid['expected_tasks'] and quality['expected_tasks'] == 0:
            counts['zerowy_mianownik'] += 1
            incomplete = True
        if valid['answered_tasks'] and valid['expected_tasks'] and (
                quality['answered_tasks'] > quality['expected_tasks']):
            counts['licznik_wiekszy_od_mianownika'] += 1
            incomplete = True
            continue
        if not all(valid.values()) or quality['expected_tasks'] == 0:
            continue
        answered = quality['answered_tasks']
        expected = quality['expected_tasks']
        coverage = quality['coverage_pct']
        calculated = round(100.0 * answered / expected, 2)
        counts['porownane'] += 1
        if coverage != calculated:
            counts['rozne_coverage'] += 1
        if (coverage >= 90) != (10 * answered >= 9 * expected):
            counts['rozny_prog'] += 1
            if coverage == calculated:
                counts['rozny_prog_po_round'] += 1
    warnings = any(counts[k] for k in ('bledne_pola', 'licznik_wiekszy_od_mianownika',
                                       'rozne_coverage', 'rozny_prog', 'niezgodny_stan'))
    result['niepelne_dane'] = bool(incomplete)
    result['status'] = 'sygnaly' if warnings else 'niepelne_dane' if incomplete else 'ograniczony'
    return result
