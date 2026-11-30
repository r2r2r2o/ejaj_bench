"""Charakterystyka długości nazw w planie i checkpointach, bez serwerów/modeli."""
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace

from localbench import autobench, runner
from localbench.config import Settings


def test_duplikaty_nazw_dlugie_w_planie_nie_wydluzaja_checkpointu(monkeypatch, tmp_path):
    found = [SimpleNamespace(stem='Z' * 80, path=f'/fiction/{i}/X.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None, size_gb=1, arch='fake')
             for i in range(100)]
    class Params:
        reasons = []
        def as_text(self): return ''
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(autobench, 'derive_params', lambda *args, **kw: Params())
    with redirect_stdout(StringIO()):
        result = autobench.autobench(str(tmp_path), None, 'fake', ['quality'],
                                     str(tmp_path), Settings(), dry_run=True)
    names = [model['name'] for model in result['plan']]
    slugs = runner._checkpoint_slugs(names)
    component = f'checkpoint-20261128-213000-{slugs[-1]}.json'
    assert len(names) == len(set(names)) == 100
    assert len(names[-1]) == 278  # nazwa modelu pozostaje bez zmian
    assert len(component.encode('utf8')) <= 200
    from localbench.result_store import zapisz_json_atomowo
    assert zapisz_json_atomowo({'fikcja': True}, str(tmp_path / component)) is True
    assert not list(tmp_path.glob('.localbench-*.tmp'))


def test_dlugie_nazwy_powinny_miec_bezpieczne_unikalne_komponenty(tmp_path):
    names = ['Z' * 80 + '-2' * n for n in range(100)]
    names += ['A' * 300 + '1', 'A' * 300 + '2', 'short']
    slugs = runner._checkpoint_slugs(names)
    assert len(set(s.casefold() for s in slugs)) == len(slugs)
    assert slugs[-1] == 'short'
    assert max(map(len, slugs)) <= 200
    assert slugs == runner._checkpoint_slugs(names)
    for slug in slugs:
        component = f'checkpoint-20261128-213000-{slug}.json'
        assert len(component.encode('utf8')) <= 232
        path = tmp_path / component
        path.write_text('fikcja', encoding='utf8')
        assert path.read_text(encoding='utf8') == 'fikcja'


def test_sufiks_nie_zajmuje_istniejacego_sluga_i_obsluguje_kolizje_skrotu():
    import hashlib
    long_name = 'A' * 200
    compact = 'A' * 143 + '-' + hashlib.sha256(long_name.encode('ascii')).hexdigest()[:16]
    short = 'Z' * 150
    names = [long_name, long_name, compact, short, short, short + '--5']
    slugs = runner._checkpoint_slugs(names)
    assert len({s.casefold() for s in slugs}) == len(names)
    assert slugs[0] == compact
    assert slugs[2] != compact
    assert slugs[4] != short + '--5'
    assert slugs[5] == short + '--5'
