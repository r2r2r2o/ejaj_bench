"""test_2269_fault_correction_mentions_header_as_wrong — wyodrębnione z tests/test_staged_shard06_final_test_f0275.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import importlib.util
from pathlib import Path

root=Path(__file__).resolve().parents[1]/'localbench/tasks'


def load(name):
 spec=importlib.util.spec_from_file_location('localbench.tasks._probe_'+name,root/(name+'.py'))
 m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def test_fault_correction_mentions_header_as_wrong():
 old=load('_internal/soap_review')
 from localbench.tasks import get_task
 ev=old.fault_body(get_task('soap-h-koperta-blad').evaluator)
 answer='W kopercie XML nie jest prawdą, że Fault jest w Header. Fault jest w Body; przechwyć surową odpowiedź i sprawdź kod błędu. Przy błędzie połączenia nie ma żadnej odpowiedzi.'
 assert ev(answer)[0]==1,ev(answer)

