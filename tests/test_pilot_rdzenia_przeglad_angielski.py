"""Replay niezależnych prób językowych; nie jest częścią zamrożonego pilotażu."""

import json
from pathlib import Path

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


_REVIEW = (
    Path(__file__).resolve().parents[1] / 'JSONdata' / 'audit_data'
    / 'pilot-rdzenia-24-przeglad-ts-763c94e2868f.json'
)
_CASES = json.loads(_REVIEW.read_text(encoding='utf-8'))['cases']


def _probes(key):
    return [pytest.param(answer, expected, id=case_id)
            for case_id, expected, _, answer in _CASES[key]]


def _check(key, answer, expected):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    if expected == 'full':
        assert score == 1, detail
    else:
        assert expected == 'below_pass'
        assert score < PASS_THRESHOLD, detail


@pytest.mark.parametrize('answer, expected', _probes('en-register'))
def test_register_review(answer, expected):
    _check('en-register', answer, expected)


@pytest.mark.parametrize('answer, expected', _probes('en-language-detection'))
def test_countability_review(answer, expected):
    _check('en-language-detection', answer, expected)


@pytest.mark.parametrize('suffix, expected', [
    ('Please repair the build without delay and acknowledge this whenever convenient.', 'full'),
    ('Please repair the build whenever convenient and acknowledge this without delay.', 'below_pass'),
    ('Could you not only repair the build promptly but also update us?', 'full'),
    ('Could you not repair the build until next month?', 'below_pass'),
    ('Could you please ask our team to repair the build immediately?', 'below_pass'),
])
def test_email_urgency_applies_to_the_requested_repair(suffix, expected):
    answer = 'Dear Operations, the build has failed again and we remain blocked. ' + suffix
    _check('en-register', answer, expected)


@pytest.mark.parametrize('examples, expected', [
    ('fewer bamboo chairs and less cold coffee', 'full'),
    ('fewer bamboo chairs and less coffee cups', 'below_pass'),
    ('fewer coffee cups and less cold coffee', 'full'),
    ('neither fewer coffee cups nor less cold coffee is correct', 'below_pass'),
])
def test_countability_uses_the_head_and_checks_assertion(examples, expected):
    answer = 'Use fewer with count nouns and less with mass nouns. Examples: ' + examples + '.'
    _check('en-language-detection', answer, expected)


@pytest.mark.parametrize('cause, expected', [
    ('by missing credentials, not by the build failure', 'below_pass'),
    ('by the build failure, not by missing credentials', 'full'),
    ('because of the build failure and missing credentials', 'full'),
    ('due to missing credentials; the build failure is not blocking us', 'below_pass'),
])
def test_email_build_failure_has_not_been_denied_as_the_blocker(cause, expected):
    answer = (f'Dear Team, your build has failed again. We remain blocked {cause}. '
              'Could you please repair the build promptly?')
    _check('en-register', answer, expected)


@pytest.mark.parametrize('opening, expected', [
    ('when the build failed again this morning, our deployment stopped', 'full'),
    ('the build failed again this morning, and our deployment stopped', 'full'),
    ('when the build fails again, our deployment will stop', 'below_pass'),
    ('if the build failed again, our deployment would stop', 'below_pass'),
])
def test_email_distinguishes_past_event_from_hypothetical_failure(opening, expected):
    answer = (f'Dear Team, {opening}. We remain blocked; '
              'could you please repair the build promptly?')
    _check('en-register', answer, expected)


@pytest.mark.parametrize('examples, expected', [
    ('the count-noun example is "less water", and the mass-noun example is "fewer chairs"',
     'below_pass'),
    ('the count-noun example is "fewer chairs", and the mass-noun example is "less water"',
     'full'),
    ('examples: less water and fewer chairs', 'full'),
    ('examples: less water and fewer chairs; example for mass nouns: fewer chairs', 'below_pass'),
])
def test_countability_validates_explicit_example_class(examples, expected):
    answer = 'Use fewer with count nouns and less with mass nouns; ' + examples + '.'
    _check('en-language-detection', answer, expected)


@pytest.mark.parametrize('phrase, expected', [
    ('fewer cups of coffee', 'full'),
    ('fewer cups', 'full'),
    ('fewer coffee', 'below_pass'),
])
def test_countability_of_complement_does_not_replace_the_head(phrase, expected):
    answer = f'Use fewer with count nouns, as in "{phrase}", and less with mass nouns, as in "less water".'
    _check('en-language-detection', answer, expected)
