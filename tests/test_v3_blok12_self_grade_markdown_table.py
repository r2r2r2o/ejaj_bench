"""B119: tylko poprawny zapis kreski w tabeli; to nie sanitizer Markdown."""
import pytest
from localbench.answers_report import write_details


def document(grade=True):
    rec={'key':'fake-key','domain':'d','title':'t','score':1.,'answer':'A | B'}
    if grade:
        rec.update(self_grade_pct=80.,self_grade_cumulative_pct=60.,self_grade_gate_ok=True)
    return {'models':[{'name':'model','quality':{'tasks':[rec]}}]}


def test_samoocena_ma_uciekniete_separatory_w_wierszu(tmp_path):
    path=tmp_path/'d.md';write_details(document(),str(path))
    rows=[s for s in path.read_text().splitlines() if s.startswith('| **model**')]
    assert len(rows)==1
    assert r'A \| B' in rows[0]
    assert r'Samoocena: 80.0% \| skumulowana wg poziomów: 60.0% \| OK \| waga w rankingu 0.0' in rows[0]


def test_widocznosc_w_parserze_tabel_jesli_dostepny(tmp_path):
    markdown_it=pytest.importorskip('markdown_it')
    path=tmp_path/'d.md';write_details(document(),str(path))
    html=markdown_it.MarkdownIt('default',{'html':True}).render(path.read_text())
    assert '<sub>Samoocena: 80.0% | skumulowana wg poziomów: 60.0% | OK | waga w rankingu 0.0</sub>' in html


def test_bez_samooceny_nie_dopisuje_samooceny(tmp_path):
    path=tmp_path/'d.md';write_details(document(False),str(path))
    row=next(s for s in path.read_text().splitlines() if s.startswith('| **model**'))
    assert 'Samoocena' not in row and r'A \| B' in row
