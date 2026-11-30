"""Referencje zadań naprawione bez zmiany poziomu ani evaluatora."""
import json
from pathlib import Path

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


def test_docker_layer_answer_rozroznia_warstwy_od_metadanych():
    t = get_task('docker-podstawy')
    assert 'LABEL' in t.solution and 'CMD' in t.solution
    assert 'Każda instrukcja' not in t.expect
    assert 'Każda instrukcja' not in t.solution
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0
    assert _evaluate(t, t.expect, cs_compile=False)[0] == 1.0


def test_cpp_ub_reference_has_final_and_destructor_contract():
    t = get_task('cpp-h-wirtualny-destruktor')
    assert 'undefined' in t.solution.lower() and 'niezdefiniowan' in t.solution.lower()
    assert 'final' in t.solution
    assert 'virtual ~B() = default' in t.solution
    assert 'woła się tylko destruktor bazowy' not in t.expect
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0
    assert _evaluate(t, t.expect, cs_compile=False)[0] == 1.0


def test_public_specs_for_docker_and_cpp_match_manifest():
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    for key in ['docker-podstawy', 'cpp-h-wirtualny-destruktor']:
        saved = manifest['tasks'][key]
        actual = TaskSpec.from_task(get_task(key), source_path=saved['source_path']).to_public_dict()
        assert actual == saved
