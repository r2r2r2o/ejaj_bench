"""Ograniczenia zegara monotonicznego i globalnej kolejności logów."""
import json
from pathlib import Path

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


def test_zegar_monotoniczny_not_presented_as_ntp_raw_equivalent():
    t = get_task('bledy-v-zegar-monotoniczny-i-logi')
    text = ' '.join((t.solution, t.expect)).lower()
    assert 'monotonic_raw' in text or 'częstotliwości' in text or 'czestotliwosci' in text
    assert 'nie podlega korek' not in text.replace(' ', '')
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0
    assert _evaluate(t, t.expect, cs_compile=False)[0] == 1.0


def test_global_order_question_requires_coordination_not_only_local_counter():
    t = get_task('bledy-v-zegar-monotoniczny-i-logi')
    lowered = (t.prompt + ' ' + t.solution).lower()
    assert 'global' in lowered and 'lamport' in lowered
    assert 'fizycznej' in lowered or 'fizyczna' in lowered
    assert 'sequencer' in lowered or 'dziennika z konsensusem' in lowered


def test_zegar_monotoniczny_public_manifest_is_consistent():
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    saved = manifest['tasks']['bledy-v-zegar-monotoniczny-i-logi']
    assert TaskSpec.from_task(get_task('bledy-v-zegar-monotoniczny-i-logi'), source_path=saved['source_path']).to_public_dict() == saved
