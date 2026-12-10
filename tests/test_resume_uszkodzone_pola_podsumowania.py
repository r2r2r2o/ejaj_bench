"""Niepoprawne pozostałe pola wejścia nie powinny kończyć resume tracebackiem."""
from copy import deepcopy
import json
import subprocess
import sys

import pytest
from proc_zegar import zegar


def _rec():
    return {'key': 'k', 'domain': 'fake', 'level': 1, 'score': .5, 'error': False}


def _model(name):
    return {'name': name, 'quality': {'run_spec_id': 'id-'+name,
            'planned_keys': ['k'], 'tasks': [_rec()]}}


@pytest.mark.parametrize('model_index', [0, 1])
@pytest.mark.parametrize('field,value', [('domain', ['niehashowalna']), ('level', float('inf')),
                                         ('tokens_in', float('inf')), ('wall_s', 'nie liczba')])
def test_odmowa_uszkodzonego_pola_przed_zapisem(tmp_path, model_index, field, value):
    doc = {'models': [_model('A'), _model('B')]}
    doc['models'][model_index]['quality']['tasks'][0][field] = value
    a,b,out,md = (tmp_path/n for n in ('a.json', 'b.json', 'out.json', 'out.md'))
    a.write_text(json.dumps(doc)); b.write_text(json.dumps(deepcopy(doc)))
    out.write_text('JSON_SENTINEL'); md.write_text('MD_SENTINEL')
    p = subprocess.run([sys.executable, '-m', 'localbench', 'resume', str(a), str(b),
                        '--out', str(out), '--report', str(md)], capture_output=True,
                       text=True, timeout=zegar(30))
    assert p.returncode == 2 and 'BŁĄD' in p.stdout and 'podsumowan' in p.stdout.lower()
    assert 'Traceback' not in p.stderr
    assert out.read_text() == 'JSON_SENTINEL' and md.read_text() == 'MD_SENTINEL'
