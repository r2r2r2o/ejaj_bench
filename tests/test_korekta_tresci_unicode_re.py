"""Dookreślony silnik regex w zadaniu Unicode."""
import json
import re
from pathlib import Path

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.spec import TaskSpec


def test_unicode_regex_task_specifies_python_re_and_regex_distinction():
    t = get_task('rx-v-unicode-klasy')
    assert 'Pythonie 3' in t.prompt and '`str`' in t.prompt
    assert 'flag' in t.solution.lower() and 'standard' in t.solution.lower() and 'regex' in t.solution
    assert '\\p{L}' in t.solution and 're' in t.solution
    assert 'NFC/NFD' in t.solution
    assert _evaluate(t, t.solution, cs_compile=False)[0] == 1.0
    assert _evaluate(t, t.expect, cs_compile=False)[0] == 1.0


def test_standard_re_literal_and_ascii_behavior_for_constants():
    assert re.fullmatch(r'[^\W\d_]+', 'żЖ')
    assert re.fullmatch(r'[^\W\d_]+', 'é')
    assert not re.fullmatch(r'[^\W\d_]+', '1_')
    assert re.fullmatch(r'\w+', '1_')
    assert re.fullmatch(r'\w+', 'żЖ')
    assert not re.fullmatch(r'\w+', 'ż', re.ASCII)


def test_unicode_regex_public_manifest_is_consistent():
    manifest = json.loads((Path(__file__).resolve().parents[1] / 'manifest/task-spec-v3.json').read_text())
    saved = manifest['tasks']['rx-v-unicode-klasy']
    assert TaskSpec.from_task(get_task('rx-v-unicode-klasy'), source_path=saved['source_path']).to_public_dict() == saved
