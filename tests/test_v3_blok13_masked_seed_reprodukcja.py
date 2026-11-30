"""Kontrakt lokalny i ograniczenia opisu masked-v2, bez modeli."""
from pathlib import Path
import pytest
from localbench.v3.self_grade import _self_grade_order, SelfGradeResult


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3', '1')


@pytest.mark.parametrize('seed', [None, 0, 17, -42])
def test_stale_klucz_i_seed_daja_te_sama_poprawna_permutacje(seed):
    expected = _self_grade_order('test-fikcyjny-1', seed)
    assert set(expected) == {'wlasna', 'wzorzec', 'kontrola'}
    assert len(expected) == 3
    assert all(_self_grade_order('test-fikcyjny-1', seed) == expected for _ in range(25))
    assert SelfGradeResult(answer_order=expected).as_record()['self_grade_answer_order'] == list(expected)


def test_opis_nie_obiecuje_przenosnej_reprodukcji_z_seeda():
    readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
    section = readme.split('maskowane i permutowane deterministycznie (`masked-v2`)', 1)[1].split('\n\n', 1)[0]
    assert 'self_grade_answer_order' in section
    assert 'Python' in section and 'shuffle' in section
    assert 'seed=None' in section
    assert 'nie gwarantuje' in section
