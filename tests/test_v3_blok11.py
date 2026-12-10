"""Regresje bloku 11: syntetyczne dane; bez zmiany score i rankingu."""
import json
import subprocess
import sys
from pathlib import Path

import pytest
from proc_zegar import zegar

ROOT = Path(__file__).resolve().parents[1]


def _deeply_nested(depth=10000):
    node = 0
    for _ in range(depth):
        node = [node]
    return node


def test_runspec_integrity_rejects_unserializably_deep_core():
    from localbench.runspec import SCHEMA_VERSION, verify_runspec_integrity
    document = {
        'schema_version': SCHEMA_VERSION, 'spec_id': '0' * 64,
        'app_version': 'test', 'scoring': {}, 'model': {}, 'settings': {},
        'planned_keys': [], 'prompts': {'x': _deeply_nested()},
    }
    assert verify_runspec_integrity(document)['status'] == 'nieznany'


@pytest.mark.parametrize('tool', ['audyt_runspec_integrity.py', 'audyt_resume_metadata.py'])
def test_audit_cli_deep_json_is_unknown_not_traceback(tool, tmp_path):
    path = tmp_path / 'synthetic.json'
    path.write_text('[' * 10000 + '0' + ']' * 10000, encoding='utf-8')
    completed = subprocess.run([sys.executable, str(ROOT / 'tools' / tool), str(path)],
                               text=True, capture_output=True, check=False, timeout=zegar(30))
    assert completed.returncode == 2
    assert json.loads(completed.stdout)['status'] == 'nieznany'
    assert 'Traceback' not in completed.stderr


@pytest.mark.parametrize('results', [None, [], 'not an object', 1, {'models': 3}])
@pytest.mark.parametrize('reporter_name', ['comparison', 'replicate'])
def test_reporters_reject_malformed_container_without_crash(results, reporter_name):
    from localbench.v3.reporter import ComparisonReporter
    from localbench.v3.replicate_reporter import ReplicateComparisonReporter
    reporter = ComparisonReporter() if reporter_name == 'comparison' else ReplicateComparisonReporter()
    assert reporter.aggregate(results)['dostepne'] is False


def test_comparison_reports_warn_bootstrap_coverage_is_not_validated():
    from localbench.tasks import TASKS
    from localbench.v3.reporter import comparison_report, comparison_markdown
    rows_a = [{'key': t.key, 'level': 1, 'score': .8} for t in TASKS[:2]]
    rows_b = [{'key': t.key, 'level': 1, 'score': .4} for t in TASKS[:2]]
    doc = {'models': [{'name': 'A', 'quality': {'tasks': rows_a}},
                      {'name': 'B', 'quality': {'tasks': rows_b}}]}
    result = comparison_report(doc)
    assert result['ogolem']['delta'] == 40.0
    assert result['ci_pokrycie'] == 'niewalidowane'
    assert 'asymetrycznych' in result['ostrzezenie_ci']
    md = comparison_markdown(doc, precomputed=result)
    assert 'Ograniczenie bootstrapu' in md and 'asymetrycznych' in md
    # Stare precomputed również dostają ostrzeżenie.
    result.pop('ostrzezenie_ci'); result.pop('ci_pokrycie')
    assert 'Ograniczenie bootstrapu' in comparison_markdown(doc, precomputed=result)
