"""Ostrzeżenie o osobnych rodzinach ogół/grupy; bez zmiany CI i rankingu."""
from localbench.tasks import TASKS
from localbench.v3.reporter import comparison_report, comparison_markdown


def test_result_and_markdown_do_not_imply_joint_95_for_all_ten():
    rows=lambda score:[{'key':t.key,'level':1,'score':score} for t in TASKS[:3]]
    doc={'models':[{'name':'A','quality':{'tasks':rows(.8)}},{'name':'B','quality':{'tasks':rows(.4)}}]}
    r=comparison_report(doc)
    assert 'wspólnej' in r['ostrzezenie_rodzina_ci']
    assert 'ogół' in r['ostrzezenie_rodzina_ci']
    md=comparison_markdown(doc,precomputed=r)
    assert 'wspólnej' in md and 'grup' in md
    old=dict(r);old.pop('ostrzezenie_rodzina_ci')
    assert 'wspólnej' in comparison_markdown(doc,precomputed=old)


def test_old_unavailable_results_still_render():
    doc={}
    assert comparison_markdown(doc,precomputed={'dostepne':False}) == ''
