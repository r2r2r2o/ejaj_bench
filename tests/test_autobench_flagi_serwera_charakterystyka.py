"""Syntetyczna charakterystyka pochodzenia flag, bez uruchamiania serwera."""
from types import SimpleNamespace

import yaml

from localbench import autobench


def test_yaml_podpietego_serwera_zawiera_hipotetyczne_flagi(monkeypatch, tmp_path):
    model = SimpleNamespace(size_gb=1, path='/fiction/A.gguf')
    seen = {}
    def fake_bench(models_file, results_dir, layers, args):
        seen.update(yaml.safe_load(open(models_file, encoding='utf-8'))['models'][0])
        return {'name': 'A'}
    monkeypatch.setattr(autobench, 'run_one_bench', fake_bench)
    out = autobench._bench_existing('http://fake', 'A', model, '-c 4096 --threads 8',
                                    ['quality'], str(tmp_path), str(tmp_path), [])
    assert out == {'name': 'A'}
    # Pola pochodzą wyłącznie z założeń planu: mock nie ma wiedzy o argumentach serwera.
    assert seen['server_args'] == '-c 4096 --threads 8'
    assert seen['file'] == '/fiction/A.gguf'


def test_tozsamosc_runspec_zawiera_skierowana_deklaracje_flag():
    from localbench.config import ModelConfig
    from localbench.runspec import model_identity
    model = ModelConfig(name='A', server_args='-c 4096 --threads 8')
    assert model_identity(model)['server_args'] == '-c 4096 --threads 8'


def test_zewnetrzne_flagi_startu_nie_sa_w_server_args_dziecka(monkeypatch, tmp_path):
    from localbench.config import Settings
    model = SimpleNamespace(stem='A', path='/fiction/A.gguf', parent='', is_moe=False,
                            shards=[], parse_error=None, meta_name='', size_gb=1, arch='fake')
    class Params:
        reasons = []
        ctx = 4096
        def as_text(self): return '-c 4096'
        def to_flags(self): return ['-c', '4096']
    class Proc:
        pid = 222
        def poll(self): return 0
    class Client:
        def __init__(self, *a, **kw): pass
        def server_info(self): return {}
    seen = {}
    def fake_start(binary, path, port, flags, extra):
        seen['start_flags'] = flags
        seen['extra'] = extra
        return Proc(), '/fiction/log', []
    def fake_bench(models_file, *a):
        conf = yaml.safe_load(open(models_file, encoding='utf-8'))['models'][0]
        return {'name':'A', 'config':conf, 'quality':None, 'speed':None, 'swe':None,
                'errors':[], 'timings': {'total_s': 0}}
    monkeypatch.setattr(autobench, 'find_ggufs', lambda _: [model])
    monkeypatch.setattr(autobench, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(autobench, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(autobench, 'start_server', fake_start)
    monkeypatch.setattr(autobench, 'wait_healthy', lambda *a, **kw: (True, None))
    monkeypatch.setattr(autobench, 'stop_server', lambda *a, **kw: None)
    monkeypatch.setattr(autobench, 'LLMClient', Client)
    monkeypatch.setattr(autobench, '_probe', lambda *a: (True, None))
    monkeypatch.setattr(autobench, 'run_one_bench', fake_bench)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = autobench.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                                 str(tmp_path / 'out'), Settings(), skip_loaded=False,
                                 extra_server_args=['--special', 'value'])
    assert seen == {'start_flags':['-c','4096'], 'extra':['--special','value']}
    assert result['models'][0]['config']['server_args'] == '-c 4096'


def test_raport_autobench_ostrzega_o_planowanych_flagach_bez_podmiany_danych(tmp_path):
    from localbench.report import write_markdown
    data = {'meta': {'app': 'localbench-autobench'}, 'models': [
        {'name': 'A', 'config': {'server_args': '-c 4096'}}]}
    path = tmp_path / 'report.md'
    write_markdown(data, str(path))
    text = path.read_text(encoding='utf-8')
    assert 'server_args' in text
    assert 'planowan' in text.lower()
    assert 'faktyczn' in text.lower()
    assert data['models'][0]['config']['server_args'] == '-c 4096'
