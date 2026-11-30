"""Diagnostyka nieznanej populacji bez modyfikacji wyniku ani bramki."""


def synthetic_report():
    from localbench.v3.reporter import comparison_report
    a=[{'key':f'fictional-{i}', 'level':1, 'score':.8 if i%2 else .7} for i in range(60)]
    b=[{'key':f'fictional-{i}', 'level':1, 'score':.3} for i in range(60)]
    return comparison_report({'models':[{'name':'A','quality':{'tasks':a}},
                                         {'name':'B','quality':{'tasks':b}}]})


def test_unknown_task_count_is_explicit_and_overall_gate_unchanged():
    r=synthetic_report()
    assert r['ogolem']['delta']==45.0 and r['ogolem']['statistical_gate_passed'] is True
    assert r['ogolem']['publishable'] is False
    assert r['pary_nieznana_grupa']==60
    assert 'ogólny' in r['ostrzezenie_pochodzenie'].lower()
    assert '60' in r['ostrzezenie_pochodzenie']
    g=next(g for g in r['grupy'] if g['grupa']=='nieznana')
    assert g['n']==60 and g['publishable'] is False


def test_markdown_warns_even_for_old_precomputed_report():
    from localbench.v3.reporter import comparison_markdown
    r=synthetic_report()
    assert 'Ostrzeżenie o pochodzeniu' in comparison_markdown({},precomputed=r)
    r.pop('pary_nieznana_grupa');r.pop('ostrzezenie_pochodzenie')
    md=comparison_markdown({},precomputed=r)
    assert 'Ostrzeżenie o pochodzeniu' in md and '60' in md


def test_known_tasks_do_not_report_unknowns():
    from localbench.tasks import TASKS
    from localbench.v3.reporter import comparison_report
    a=[{'key':t.key,'level':1,'score':.8} for t in TASKS[:2]]
    b=[{'key':t.key,'level':1,'score':.3} for t in TASKS[:2]]
    r=comparison_report({'models':[{'name':'A','quality':{'tasks':a}},
                                  {'name':'B','quality':{'tasks':b}}]})
    assert r['pary_nieznana_grupa']==0 and r['ostrzezenie_pochodzenie'] is None
