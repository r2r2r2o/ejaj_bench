"""test_2268_later_contradiction_is_not_accepted — wyodrębnione z tests/test_staged_shard06_final_test_f0275.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import importlib.util
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def test_later_contradiction_is_not_accepted():
 old=load('_internal/soap_review')
 from localbench.tasks import get_task
 t=get_task('soap-h-koperta-blad');ev=old.fault_body(t.evaluator)
 answer='W kopercie XML Fault jest w Body, kod i opis, przechwyć surową odpowiedź. Naprawdę Fault znajduje się wyłącznie w Header, a nie w Body.'
 assert ev(answer)[0] < 2/3

