"""B163: audyt per poziom nie powinien zaliczać pustego porównania."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest
from localbench.scoring import summarize
from tools.audits.self_grade_levels_audit import audit_self_grade_levels
from proc_zegar import zegar

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize('rows', [[], [{'key': 'fake-error', 'error': True}]])
def test_puste_lub_wylacznie_bledy_sa_niepelne(rows):
    data = {'models': [{'quality': summarize(rows)}]}
    original = copy.deepcopy(data)
    result = audit_self_grade_levels(data)
    assert data == original
    assert result['status'] == 'niepelne_dane'
    assert result['niepelne_dane'] is True
    assert result['liczniki']['modele_bez_aktywnych_rekordow'] == 1


def test_mieszane_modele_nie_udaja_pelnej_kontroli():
    data = {'models': [
        {'quality': summarize([{'key': 'fake', 'level': 1, 'score': .5, 'self_grade_pct': 50}])},
        {'quality': summarize([])},
    ]}
    r = audit_self_grade_levels(data)
    assert r['status'] == 'niepelne_dane'
    assert r['liczniki']['modele_bez_aktywnych_rekordow'] == 1


def test_sygnaly_nad_niepelna_proba():
    quality = summarize([])
    quality['by_level']['6'] = {'self_grade_pct': 70}
    r = audit_self_grade_levels({'models': [{'quality': quality}]})
    assert r['status'] == 'sygnaly' and r['niepelne_dane'] is True
    assert r['liczniki']['nadmiar_grupy'] == 1
    assert r['liczniki']['modele_bez_aktywnych_rekordow'] == 1


def test_cli_pusta_lista_zwraca_2_bez_sciezki(tmp_path):
    path = tmp_path / 'private-file.json'
    path.write_text(json.dumps({'models': [{'quality': summarize([])}]}), encoding='utf-8')
    proc = subprocess.run([sys.executable, str(ROOT / 'tools/audyt_samooceny_poziomow.py'), str(path)],
                          capture_output=True, text=True, timeout=zegar(20))
    assert proc.returncode == 2 and not proc.stderr and 'private-file' not in proc.stdout
    assert json.loads(proc.stdout)['status'] == 'niepelne_dane'
