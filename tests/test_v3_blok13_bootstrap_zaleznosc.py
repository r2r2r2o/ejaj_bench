"""Jawność ograniczeń bootstrapu; diagnostyka bez zmiany rankingu."""
from pathlib import Path

from localbench.tasks import TASKS
from localbench.v3.reporter import comparison_markdown, comparison_report


def _synthetic_results():
    return {'models': [
        {'name': 'A', 'quality': {'tasks': [
            {'key': t.key, 'level': 1, 'score': v}
            for t, v in zip(TASKS[:3], [.8, 1.0, .4])]}},
        {'name': 'B', 'quality': {'tasks': [
            {'key': t.key, 'level': 1, 'score': v}
            for t, v in zip(TASKS[:3], [.4, .3, .5])]}},
    ]}


def _assert_mention(text):
    text = text.lower()
    assert 'zależno' in text or 'zaleznos' in text
    assert 'zada' in text
    assert 'niepewno' in text


def test_json_report_explicitly_warns_about_dependent_tasks():
    report = comparison_report(_synthetic_results())
    assert report['dostepne'] is True
    _assert_mention(report['ostrzezenie_ci'])


def test_markdown_warns_even_for_old_precomputed_result():
    doc = _synthetic_results()
    report = comparison_report(doc)
    report.pop('ostrzezenie_ci', None)
    report.pop('ci_pokrycie', None)
    md = comparison_markdown(doc, precomputed=report)
    warning = next(line for line in md.splitlines() if line.startswith('**Ograniczenie bootstrapu:**'))
    _assert_mention(warning)


def test_readme_reports_resampling_and_dependence_limit():
    text = (Path(__file__).parents[1] / 'README.md').read_text(encoding='utf8')
    start = text.index('Kalibracja panelowa jest **wyłączona**')
    end = text.index('Nie ma automatycznego wyboru', start)
    segment = text[start:end]
    _assert_mention(segment)
    assert 'bootstrap' in segment.lower()
