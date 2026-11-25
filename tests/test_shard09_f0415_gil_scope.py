"""Regresja F0415: diagnoza GIL z kwalifikatorem interpretera (2 zadania).

Serializacja przez GIL dotyczy CPython ze standardowym GIL-em — build
free-threaded (od 3.13) tej blokady nie ma. V wymaga nazwania zakresu,
U wymaga drugiej drogi wyjścia dla CPU (kod natywny), bo prompt pyta
o DWIE drogi.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

V = 'py-v-gil-i-watki'
U = 'py-u-gil-a-watki'
UNQUALIFIED = ('W CPythonie działa GIL: tylko jeden wątek wykonuje kod Pythona naraz. '
               'Wątki pomagają przy I/O — sieć, dysk, czekanie. Do liczenia procesy (multiprocessing).')
SINGLE_REMEDY = ('Przyczyną jest GIL: jeden wątek naraz liczy na CPU. Wątki pomagają przy I/O i czekaniu. '
                 'Droga wyjścia: procesy (multiprocessing).')

def test_references_full_credit():
    assert _evaluate(get_task(V), get_task(V).solution or '')[0] == 1.0
    assert _evaluate(get_task(U), get_task(U).solution or '')[0] == 1.0

def test_prompts_state_gil_enabled_assumption():
    assert 'standardowym' in (get_task(V).prompt or '')
    assert 'standardowym' in (get_task(U).prompt or '')

def test_unqualified_diagnosis_loses_scope_group():
    assert _evaluate(get_task(V), UNQUALIFIED)[0] == 0.8

def test_single_remedy_loses_second_path_group():
    assert _evaluate(get_task(U), SINGLE_REMEDY)[0] == 0.8
