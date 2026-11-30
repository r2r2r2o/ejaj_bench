"""Tekst wyjaśniający, co oznaczają liczniki samooceny we współczesnym podsumowaniu."""
from pathlib import Path
from localbench.report import write_markdown


def test_tabela_samooceny_ma_ograniczenia_w_samym_raporcie(tmp_path):
    q={'pct':50,'tasks':[],'self_grade_pct':75,'self_grade_gate_ok_pct':0,
       'self_grade_context_cleared_pct':0,'context_isolation_ok':True}
    d={'meta':{},'models':[{'name':'fikcyjny','quality':q,'swe':{},'errors':[]}]}
    t=Path(write_markdown(d,str(tmp_path/'s.md'))).read_text(encoding='utf-8').lower()
    assert 'wszystkie odpowiedzi' in t and 'brakującymi lub niepoprawnymi flagami' in t
    assert 'nie dowodzi faktycznego niepowodzenia' in t
    assert 'starszych wersji' in t and 'niezależn' in t
