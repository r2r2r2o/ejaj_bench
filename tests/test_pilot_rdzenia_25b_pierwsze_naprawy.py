"""Pierwszy pakiet napraw trzeciej partii; niezależne kontrole granic pól."""

import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution


@pytest.mark.parametrize(('key', 'answer'), [
    ('en-collocations', '1) on, 2) of, 3) at, 4) in or on'),
    ('en-collocations', '1) only, 2) offered, 3) atlas, 4) inside'),
    ('en-article-choice', '1) a, 2) The, 3) an'),
    ('en-article-choice', '1) an, 2) A, 3) an'),
    ('en-article-choice', '1) an, 2) The, 3) —'),
    ('en-article-choice', '1) an, 2) The, 3) an or a'),
    ('log-notacja-zbiorow', 'A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3,7,8}, |A∩B|: 3'),
    ('log-notacja-zbiorow', 'A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 4'),
    ('log-notacja-zbiorow', 'A∩B: {4,5,6}, A∖B: {1,2,3}, |A∩B|: 3'),
    ('log-notacja-zbiorow', 'A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 3; A∩B: {}'),
    ('log-notacja-zbiorow', 'A∩B: {4,5,6}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3}, |A∩B|: 3/2'),
    ('mat-ciag-geometryczny', 'q = 2 lub −2'),
    ('mat-ciag-geometryczny', 'q = 2/3'),
    ('mat-ciag-geometryczny', 'q = 2 ('),
    ('mat-ciag-geometryczny', 'q = 3; q = 2.'),
])
def test_required_fields_reject_ambiguity(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score < PASS_THRESHOLD, detail


@pytest.mark.parametrize(('key', 'answer'), [
    ('en-collocations', '1) On,\n2) of,\n3) at,\n4) in'),
    ('en-collocations', '1) upon, 2) in, 3) at, 4) in'),
    ('en-article-choice', '1) an,\n2) the,\n3) an'),
    ('log-notacja-zbiorow', 'A∩B: {6, 5, 4},\nA∪B: {8,7,6,5,4,3,2,1}, A∖B: {1,2,3}, |A∩B|: 3'),
    ('mat-ciag-geometryczny', 'q = 8/4'),
    ('mat-ciag-geometryczny', 'q = 2 (ponieważ q³ = 8).'),
])
def test_valid_variants_remain_full(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 1, detail


@pytest.fixture
def isolated():
    status = exec_policy()
    if status['mode'] != 'isolated' or status['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji')


@pytest.mark.toolchain
@pytest.mark.parametrize(('key', 'alter'), [
    ('kod-statystyki', lambda ref: ref.split('\n', 1)[1].rsplit('```', 1)[0]),
    ('kod-liczby-rzymskie', lambda ref: ref + '\nTak działa zapis rzymski.'),
    ('kod-json-flatten', lambda ref: ref + '\n```python\npass\n```'),
])
def test_declared_python_format_is_mandatory(isolated, key, alter):
    task = get_task(key)
    assert task is not None
    ref = reference_solution(task)
    assert ref and _evaluate(task, ref)[0] == 1
    score, detail = _evaluate(task, alter(ref))
    assert score == 0 and 'jeden kompletny blok' in detail


@pytest.mark.toolchain
def test_sql_must_select_by_salary_not_fixture_ids(isolated):
    task = get_task('sqlite-podstawy')
    assert task is not None
    correct = 'SELECT imie, pensja FROM pracownicy WHERE 4000 < pensja ORDER BY pensja DESC;'
    wrong = 'SELECT imie, pensja FROM pracownicy WHERE id IN (1, 3) ORDER BY pensja DESC;'
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
