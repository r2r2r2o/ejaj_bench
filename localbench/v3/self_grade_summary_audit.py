"""Opt-in kontrola spójności trzech deklaracji samooceny ze szczegółami.

Nie waliduje pochodzenia, kompletności planu, poziomów, poprawności samooceny,
rankingu, wywołania modelu ani izolacji. Brak ostrzeżeń nie jest potwierdzeniem
dowolnej z tych rzeczy. Nie zwraca danych z rekordów.
"""
from __future__ import annotations

import math
from typing import Any
from localbench.scoring import self_grade_mean_pct, self_grade_value, self_grade_weighted_pct

_MAX_MODELS = 128
_MAX_RECORDS = 50000
_NOTE = (
    "Porównano wyłącznie licznik, nieważoną i ważoną średnią z zadeklarowanymi "
    "rekordami wg bieżących funkcji scoringu. Brak ostrzeżeń nie dowodzi pochodzenia, "
    "kompletności planu, poprawnego self-grade, izolacji, kalibracji, "
    "poprawności score ani rankingu. Poziomy nie są walidowane, a historyczne "
    "reguły wagi dopuszczają niepoprawne poziomy; nie badano pól per poziom. "
    "Filtr przyjmuje numeryczny tekst i nie wyklucza self_grade_error."
)


def _valid_mean(value: Any) -> bool:
    if value is None:
        return True
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and 0 <= value <= 100
    except OverflowError:
        return False


def audit_self_grade_summary(document: Any) -> dict[str, Any]:
    """Agregaty bez nazw, kluczy i treści; nigdy nie mutuje wejścia."""
    names = ("modele", "modele_nieobiektowe", "modele_bez_listy_tasks",
             "rekordy_obiektowe", "rekordy_nieobiektowe", "bez_sygnalu_error",
             "wartosci_numeryczne", "numeryczne_z_bledem_samooceny",
             "brak_licznika", "bledny_licznik", "rozne_liczniki",
             "brak_sredniej", "bledna_srednia", "rozne_srednie",
             "brak_sredniej_wazonej", "bledna_srednia_wazona",
             "nieobliczalna_srednia_wazona", "rozne_srednie_wazone")
    signals = dict.fromkeys(names, 0)
    result: dict[str, Any] = {"status": "niepelne_dane", "niepelne_dane": True,
                              "sygnaly": signals, "zastrzezenie": _NOTE}
    if not isinstance(document, dict) or not isinstance(document.get("models"), list):
        return result
    models = document['models']
    if len(models) > _MAX_MODELS:
        raise ValueError("zbyt wiele modeli")
    signals['modele'] = len(models)
    incomplete = not models
    for model in models:
        if not isinstance(model, dict):
            signals['modele_nieobiektowe'] += 1
            incomplete = True
            continue
        quality = model.get('quality')
        if not isinstance(quality, dict) or not isinstance(quality.get('tasks'), list):
            signals['modele_bez_listy_tasks'] += 1
            incomplete = True
            continue
        tasks = quality['tasks']
        if len(tasks) > _MAX_RECORDS:
            raise ValueError("zbyt wiele rekordow")
        valid = [r for r in tasks if isinstance(r, dict)]
        bad = len(tasks)-len(valid)
        signals['rekordy_obiektowe'] += len(valid)
        signals['rekordy_nieobiektowe'] += bad
        incomplete |= bool(bad)
        accepted = [r for r in valid if not r.get('error') and self_grade_value(r) is not None]
        signals['bez_sygnalu_error'] += sum(not r.get('error') for r in valid)
        signals['wartosci_numeryczne'] += len(accepted)
        signals['numeryczne_z_bledem_samooceny'] += sum(bool(r.get('self_grade_error')) for r in accepted)
        expected_mean = self_grade_mean_pct(valid)
        if 'self_grade_numeric_count' not in quality:
            signals['brak_licznika'] += 1
            incomplete = True
        elif type(quality['self_grade_numeric_count']) is not int or quality['self_grade_numeric_count'] < 0:
            signals['bledny_licznik'] += 1
            incomplete = True
        elif not bad and quality['self_grade_numeric_count'] != len(accepted):
            signals['rozne_liczniki'] += 1
        if 'self_grade_pct' not in quality:
            signals['brak_sredniej'] += 1
            incomplete = True
        elif not _valid_mean(quality['self_grade_pct']):
            signals['bledna_srednia'] += 1
            incomplete = True
        elif not bad and quality['self_grade_pct'] != expected_mean:
            signals['rozne_srednie'] += 1
        weighted_valid = False
        if 'self_grade_weighted_pct' not in quality:
            signals['brak_sredniej_wazonej'] += 1
            incomplete = True
        elif not _valid_mean(quality['self_grade_weighted_pct']):
            signals['bledna_srednia_wazona'] += 1
            incomplete = True
        else:
            weighted_valid = True
        if not bad:
            try:
                expected_weighted = self_grade_weighted_pct(valid)
            except (TypeError, ValueError, OverflowError, RecursionError):
                signals['nieobliczalna_srednia_wazona'] += 1
                incomplete = True
            else:
                if weighted_valid and quality['self_grade_weighted_pct'] != expected_weighted:
                    signals['rozne_srednie_wazone'] += 1
    warning = any(signals[k] for k in ('rozne_liczniki','rozne_srednie',
                                       'rozne_srednie_wazone','numeryczne_z_bledem_samooceny'))
    result['niepelne_dane'] = bool(incomplete)
    result['status'] = 'ostrzezenia' if warning else 'niepelne_dane' if incomplete else 'brak_wykrytych_ostrzezen'
    return result
