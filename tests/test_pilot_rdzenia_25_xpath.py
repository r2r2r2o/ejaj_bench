import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution

pytestmark = pytest.mark.toolchain

_EXPR = "book[@genre='scifi' and year>1960]/title"


@pytest.fixture(scope='module', autouse=True)
def isolated_worker():
    policy = exec_policy()
    if policy['mode'] != 'isolated' or policy['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji bez LOCALBENCH_UNSAFE_EXEC')


@pytest.mark.parametrize('answer', [
    f'XPath: //{_EXPR}',
    f'XPath: ./{_EXPR}',
    f'XPath: {_EXPR}',
    f'XPath: (/library/{_EXPR})',
    'XPath: child::book[year > 1960][@genre = "scifi"]/child::title',
])
def test_xpath_accepts_equivalent_relative_and_absolute_expressions(answer):
    task = get_task('xml-xpath')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 1.0, detail


@pytest.mark.parametrize('answer', [
    f'//{_EXPR}',
    f'Oto odpowiedź:\nXPath: //{_EXPR}',
    f'XPath: //{_EXPR}\nXPath: //book/title',
    f'```xpath\nXPath: //{_EXPR}\n```',
    f'XPath: `//{_EXPR}`',
])
def test_xpath_rejects_wrong_format_with_zero_credit(answer):
    task = get_task('xml-xpath')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 0.0, detail


@pytest.mark.parametrize('answer', [
    "XPath: book[@genre='scifi' and year>=1960]/title",
    'XPath: book[year>1960]/title',
    f'XPath: {_EXPR}/text()',
])
def test_xpath_does_not_pass_wrong_selection(answer):
    task = get_task('xml-xpath')
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score <= 0.5, detail


def test_xpath_reference_includes_prefix():
    task = get_task('xml-xpath')
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert reference == f'XPath: //{_EXPR}'
    score, detail = _evaluate(task, reference)
    assert score == 1.0, detail
