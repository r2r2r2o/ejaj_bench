"""B117: deklaracja w niepoświadczonym JSON nie jest niezależnym dowodem erase."""
from localbench.v3.calibration_report import calibration_diagnostics, calibration_diagnostics_markdown


def doc():
    return {'models':[{'name':'fixture', 'quality':{'tasks':[
        {'self_grade_pct':90,'self_grade_context_cleared':True,
         'self_grade_kv_isolation':'server_side','self_grade_protocol':'masked-v2'},
        {'self_grade_pct':70,'self_grade_kv_isolation':'client_only'},
        {'self_grade_pct':80,'self_grade_context_cleared':True,
         'self_grade_kv_isolation':'server_side'},
    ]}}]}


def test_stary_klucz_zachowany_jako_deklaracja_nie_dowod():
    d=calibration_diagnostics(doc());m=d['modele'][0]
    assert m['potwierdzony_erase']==1 and m['client_only']==1 and m['izolacja_nieznana']==1
    assert m['kwalifikowane_do_kalibracji']==0
    assert 'deklarac' in d['ograniczenie'].lower()
    assert 'niezależn' in d['ograniczenie'].lower()


def test_markdown_nie_nazywa_samych_deklaracji_potwierdzonym_erase():
    md=calibration_diagnostics_markdown(doc())
    assert 'Deklarowany erase' in md
    assert 'Erase potwierdzony' not in md
    assert 'potwierdzony_erase' in md  # historyczne API, opisane a nie przemianowane
    assert 'nie jest niezależnym potwierdzeniem' in md
    assert 'masked-v2' in md and 'server_side' in md
    assert '| fixture | 3 | 0 | 1 | 1 | 1 |' in md


def test_pusty_raport_nadal_niepokazywany():
    assert calibration_diagnostics_markdown({'models':[]}) == ''
