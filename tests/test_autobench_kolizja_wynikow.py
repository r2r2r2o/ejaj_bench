"""Test kolizji końcowych plików autobench na atrapach, bez GGUF i serwera."""
import json
from pathlib import Path
from types import SimpleNamespace

import yaml

from localbench import autobench as module
from localbench.config import Settings


def test_nazwy_modeli_sciecia_slug_nie_nadpisuja_json(monkeypatch, tmp_path):
    prefix = 'model-' + 'x' * 56
    # clean_name zachowuje oba 63-znakowe sufiksy, _slug ucina po 60.
    stems = [prefix + 'A', prefix + 'B']
    found = [SimpleNamespace(stem=s, path=f'/fikcja/{s}.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None,
                             size_gb=1, arch='fake') for s in stems]
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(module, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(module, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(module, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(module, '_scan_running_servers', lambda: 'fake-server')
    monkeypatch.setattr(module, '_server_has_model', lambda *a: True)
    monkeypatch.setattr(module, 'now_stamp', lambda: 'test-stamp')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    yaml_paths = []
    def bench(models_file, outdir, layers, args):
        yaml_paths.append(Path(models_file))
        name = yaml.safe_load(Path(models_file).read_text(encoding='utf-8'))['models'][0]['name']
        return {'name': name, 'config': {}, 'speed': None, 'quality': None,
                'swe': None, 'errors': [], 'timings': {'total_s': 0}}
    monkeypatch.setattr(module, 'run_one_bench', bench)
    result = module.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                              str(tmp_path / 'out'), Settings(), skip_loaded=True)
    assert [m['name'] for m in result['models']] == stems
    paths = list((tmp_path / 'out' / 'przebiegi').glob('*-test-stamp.json'))
    assert len(paths) == 2
    saved = {json.loads(p.read_text(encoding='utf-8'))['models'][0]['name'] for p in paths}
    assert saved == set(stems)
    assert len(set(yaml_paths)) == 2
    assert {yaml.safe_load(p.read_text(encoding='utf-8'))['models'][0]['name']
            for p in yaml_paths} == set(stems)


def test_yaml_podlaczonego_modelu_nie_zastepuje_yaml_nastepnego_startowanego(monkeypatch, tmp_path):
    found = [SimpleNamespace(stem=s, path=f'/fikcja/{s}.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None, meta_name='',
                             size_gb=1, arch='fake') for s in ('02', 'B')]
    class Params:
        reasons = []
        ctx = 4096
        def as_text(self): return 'fake'
        def to_flags(self): return []
    class Proc:
        pid = 123
        def poll(self): return 0
    class Client:
        def __init__(self, *a, **kw): pass
        def server_info(self): return {}
    monkeypatch.setattr(module, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(module, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(module, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(module, '_scan_running_servers', lambda: 'fake-server')
    monkeypatch.setattr(module, '_server_has_model', lambda _, path: path.endswith('/02.gguf'))
    monkeypatch.setattr(module, 'start_server', lambda *a, **kw: (Proc(), '/fikcja/log', []))
    monkeypatch.setattr(module, 'wait_healthy', lambda *a, **kw: (True, None))
    monkeypatch.setattr(module, 'stop_server', lambda *a, **kw: None)
    monkeypatch.setattr(module, 'LLMClient', Client)
    monkeypatch.setattr(module, '_probe', lambda *a: (True, None))
    monkeypatch.setattr(module, 'now_stamp', lambda: 'test-stamp')
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    paths = []
    def bench(models_file, outdir, layers, args):
        path = Path(models_file)
        paths.append(path)
        name = yaml.safe_load(path.read_text(encoding='utf-8'))['models'][0]['name']
        return {'name': name, 'config': {}, 'speed': None, 'quality': None,
                'swe': None, 'errors': [], 'timings': {'total_s': 0}}
    monkeypatch.setattr(module, 'run_one_bench', bench)
    result = module.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                              str(tmp_path / 'out'), Settings(), skip_loaded=True)
    assert [m['name'] for m in result['models']] == ['02', 'B']
    assert len(set(paths)) == 2
    assert [yaml.safe_load(p.read_text(encoding='utf-8'))['models'][0]['name'] for p in paths] == ['02', 'B']


def test_blad_podprocesu_na_podpietym_serwerze_podaje_rzeczywisty_problem(monkeypatch, tmp_path):
    found = [SimpleNamespace(stem='A', path='/fikcja/A.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None,
                             size_gb=1, arch='fake')]
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(module, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(module, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(module, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(module, '_scan_running_servers', lambda: 'fake-server')
    monkeypatch.setattr(module, '_server_has_model', lambda *a: True)
    monkeypatch.setattr(module, '_bench_existing', lambda *a, **kw: None)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = module.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                              str(tmp_path / 'out'), Settings(), skip_loaded=True)
    entry = result['models'][0]
    assert entry['quality'] is None
    assert 'benchmark nie zwrócił wyników' in entry['errors'][0]
    assert 'już działając' in entry['errors'][0]
    saved = json.loads(next((tmp_path / 'out').glob('bench-autobench-*.json')).read_text())
    assert saved['models'][0]['errors'] == entry['errors']


def test_merge_odmawia_wyniku_modelu_o_innej_nazwie():
    stub = module._stub('A', SimpleNamespace(arch='fake', size_gb=1, path='/fiction/A.gguf'),
                        'flags', 'benchmark nie zwrócił wyników')
    returned = {'name': 'B', 'config': {'model_id': 'B', 'file': '/fiction/B.gguf'},
                'quality': {'score': 1}, 'errors': []}
    merged = module._merge([], returned, stub)
    assert len(merged) == 1
    assert merged[0]['name'] == 'A'
    assert merged[0]['config']['file'] == '/fiction/A.gguf'
    assert merged[0]['quality'] is None
    assert merged[0]['errors'] and 'B' in merged[0]['errors'][0]
    assert returned['config']['file'] == '/fiction/B.gguf'


def test_niezgodna_nazwa_dziecka_nie_przedostaje_sie_do_wyniku_zbiorczego(monkeypatch, tmp_path):
    found = [SimpleNamespace(stem='A', path='/fikcja/A.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None,
                             size_gb=1, arch='fake')]
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(module, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(module, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(module, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(module, '_scan_running_servers', lambda: 'fake-server')
    monkeypatch.setattr(module, '_server_has_model', lambda *a: True)
    monkeypatch.setattr(module, 'run_one_bench', lambda *a, **kw: {
        'name': 'B', 'config': {'file': '/fikcja/B.gguf'}, 'quality': {'pct': 100},
        'speed': None, 'swe': None, 'errors': [], 'timings': {'total_s': 0}})
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = module.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                              str(tmp_path / 'out'), Settings(), skip_loaded=True)
    entry = result['models'][0]
    assert entry['name'] == 'A' and entry['quality'] is None
    assert entry['config']['file'] == '/fikcja/A.gguf'
    assert 'inny model' in entry['errors'][0] and 'B' in entry['errors'][0]
    saved = json.loads(next((tmp_path / 'out').glob('bench-autobench-*.json')).read_text())
    assert saved['models'] == result['models']


def test_merge_nie_nadpisuje_faktycznego_configu_i_nie_mutuje_dziecka():
    from copy import deepcopy
    stub = module._stub('A', SimpleNamespace(arch='fake', size_gb=1, path='/fiction/A.gguf'),
                        'planned-flags', 'brak')
    returned = {'name': 'A', 'config': {'base_url': 'http://example.invalid:1234',
                'model_id': 'A', 'source': 'źródło dziecka', 'file': '/fiction/A.gguf',
                'server_args': 'actual-flags', 'skip_quality': True, 'skip_swe': True},
                'quality': None, 'errors': []}
    before = deepcopy(returned)
    merged = module._merge([], returned, stub)
    assert merged[0]['config'] == before['config']
    assert returned == before


def test_podpiety_serwer_zachowuje_endpoint_w_wyniku_zbiorczym(monkeypatch, tmp_path):
    found = [SimpleNamespace(stem='A', path='/fikcja/A.gguf', parent='',
                             is_moe=False, shards=[], parse_error=None,
                             size_gb=1, arch='fake')]
    class Params:
        reasons = []
        def as_text(self): return 'fake'
        def to_flags(self): return []
    monkeypatch.setattr(module, 'find_ggufs', lambda _: found)
    monkeypatch.setattr(module, 'derive_params', lambda *a, **kw: Params())
    monkeypatch.setattr(module, 'free_port', lambda *_: 12345)
    monkeypatch.setattr(module, '_scan_running_servers', lambda: 'http://example.invalid:8080')
    monkeypatch.setattr(module, '_server_has_model', lambda *a: True)
    def bench(models_file, outdir, layers, args):
        config = yaml.safe_load(Path(models_file).read_text(encoding='utf-8'))['models'][0]
        return {'name': config['name'], 'config': config, 'quality': None,
                'speed': None, 'swe': None, 'errors': [], 'timings': {'total_s': 0}}
    monkeypatch.setattr(module, 'run_one_bench', bench)
    monkeypatch.setenv('LOCALBENCH_NO_LATEST', '1')
    result = module.autobench(str(tmp_path), None, 'fake-binary', ['quality'],
                              str(tmp_path / 'out'), Settings(), skip_loaded=True)
    entry = result['models'][0]
    assert entry['config']['base_url'] == 'http://example.invalid:8080'
    saved = json.loads(next((tmp_path / 'out').glob('bench-autobench-*.json')).read_text())
    assert saved['models'][0]['config']['base_url'] == 'http://example.invalid:8080'


def test_rozne_endpointy_tych_samych_nazw_pozostaja_odrebne_przy_scalaniu():
    from localbench.merge_utils import _scal_wpisy
    model = SimpleNamespace(arch='fake', size_gb=1, path='/fiction/A.gguf')
    stub = module._stub('A', model, 'flags', 'brak')
    first = module._merge([], {'name': 'A', 'config': {'base_url': 'http://a.invalid'},
                               'quality': {'score': 1}, 'errors': []}, stub)[0]
    second = module._merge([], {'name': 'A', 'config': {'base_url': 'http://b.invalid'},
                                'quality': {'score': 0}, 'errors': []}, stub)[0]
    target = []
    assert _scal_wpisy(target, [first, second]) == (2, 0)
    assert len(target) == 2
