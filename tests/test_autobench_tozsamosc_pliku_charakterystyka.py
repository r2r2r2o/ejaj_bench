"""Regresja ryzyka: ten sam basename nie wystarcza; brak prawdziwego serwera."""
from types import SimpleNamespace

from localbench import autobench
from localbench.config import Settings


def test_ten_sam_basename_inny_katalog_ma_nieznana_tozsamosc(monkeypatch):
    import requests
    monkeypatch.setattr(requests, 'get', lambda *a, **kw:
                        SimpleNamespace(ok=True, status_code=200, json=lambda: {'model_path': '/inne/model.gguf'}))
    assert autobench._server_has_model('http://fake', '/docelowe/model.gguf') is None


def test_fikcyjny_autobench_nie_podpina_innego_pliku_ani_nie_startuje(monkeypatch, tmp_path):
    import requests
    model = SimpleNamespace(stem='A', path='/docelowe/model.gguf', parent='', is_moe=False,
                            shards=[], parse_error=None, size_gb=1, arch='fake')
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(requests, 'get', lambda *a, **kw:
                        SimpleNamespace(ok=True, status_code=200, json=lambda: {'model_path': '/inne/model.gguf'}))
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: [model])
    monkeypatch.setattr(autobench, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(autobench, '_scan_running_servers', lambda: 'http://fake')
    called = []
    monkeypatch.setattr(autobench, '_bench_existing', lambda *a, **kw: called.append('bench'))
    monkeypatch.setattr(autobench, 'start_server', lambda *a, **kw: called.append('start'))
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = autobench.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                                 str(tmp_path / 'out'), Settings(), skip_loaded=True)
    assert called == []
    entry = result['models'][0]
    assert entry['config']['file'] == '/docelowe/model.gguf'
    assert entry['server'] is None
    assert entry['quality'] is None
    assert 'tożsamości' in entry['errors'][0]
