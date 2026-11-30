"""Pierwszeństwo ziarna CLI i ustawień; bez modelu i sieci."""
import pytest

from localbench import cli, runner
from localbench.config import ModelConfig, Settings


@pytest.mark.parametrize('file_seed,option,expected', [
    (42, [], 42), (7, [], 7), (7, ['--shuffle-seed', '11'], 11),
    (None, [], None), (None, ['--shuffle-seed', '3'], 3),
])
def test_cli_run_respektuje_ziarno_w_ustawieniach_lub_jawna_flage(monkeypatch, tmp_path, file_seed, option, expected):
    monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='A')])
    monkeypatch.setattr(cli, 'load_settings', lambda _: Settings(shuffle_seed=file_seed))
    captured = {}
    monkeypatch.setattr(runner, 'run_all', lambda models, settings, layers, outdir, **kw:
                        captured.update(shuffle_seed=settings.shuffle_seed))
    assert cli.main(['run', '--layers', 'speed', '--output', str(tmp_path), *option]) == 0
    assert captured['shuffle_seed'] == expected


@pytest.mark.parametrize('setting,flag,expected', [('7', [], 7), ('null', [], None),
                                                    ('7', ['--shuffle-seed', '23'], 23)])
def test_cli_run_czyta_zapisane_ziarno_yaml(monkeypatch, tmp_path, setting, flag, expected):
    monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='A')])
    config = tmp_path / 'settings.yaml'
    config.write_text('shuffle_seed: ' + setting + '\n', encoding='utf-8')
    seen = {}
    monkeypatch.setattr(runner, 'run_all', lambda models, settings, layers, outdir, **kw:
                        seen.update(shuffle_seed=settings.shuffle_seed))
    assert cli.main(['run', '--settings-file', str(config), '--layers', 'speed',
                     '--output', str(tmp_path), *flag]) == 0
    assert seen['shuffle_seed'] == expected


def test_jawnie_nieistniejacy_settings_file_jest_pomijany(monkeypatch, tmp_path, capsys):
    """Obserwacja kontraktu; dry-run, bez uruchomienia modelu."""
    for name in ('BENCH_TIMEOUT', 'BENCH_TEMPERATURE', 'BENCH_SEED', 'BENCH_MAX_TOKENS',
                 'BENCH_ANSWER_CHARS', 'BENCH_RESULTS_DIR', 'BENCH_SWE_STEPS', 'BENCH_SWE_TEST_TIMEOUT'):
        monkeypatch.delenv(name, raising=False)
    model_file = tmp_path / 'models.yaml'
    model_file.write_text('models:\n  - name: A\n', encoding='utf-8')
    missing = tmp_path / 'nie-ma-settings.yaml'
    rc = cli.main(['run', '--models-file', str(model_file), '--settings-file', str(missing),
                   '--layers', 'speed', '--dry-run'])
    text = capsys.readouterr().out
    assert rc == 0 and 'PLAN (dry-run)' in text and 'BŁĄD konfiguracji' not in text
    assert not missing.exists()


def test_parser_run_dopisuje_warstwy_ale_autobench_odrzuca_bench_args():
    """Parser run dokłada warstwy, walidacja autobench zapobiega rozbieżności."""
    from localbench import server_ctl
    with pytest.raises(ValueError, match='--layers'):
        server_ctl.validate_bench_args(['--layers', 'swe'])
    child = cli.build_parser().parse_args(['run', '--models-file', 'plan.yaml',
        '--output', 'wyniki-dziecka', '--layers', 'quality', '--layers', 'swe'])
    assert child.layers == ['quality', 'swe']
    # Meta rodzica dostaje wyłącznie oryginalną listę warstw.
    from localbench.autobench import _meta
    assert _meta('test', ['quality'], Settings())['layers'] == ['quality']


def test_parser_run_moglby_interpretowac_warstwa_jako_opcje():
    """Bez walidacji API argv może podmienić zarządzaną opcję; nie startujemy dziecka."""
    child = cli.build_parser().parse_args(['run', '--models-file', 'plan.yaml',
        '--output', 'wyniki-dziecka', '--layers', 'quality', '--models-file', 'inne.yaml'])
    assert child.models_file == 'inne.yaml'


def test_cli_ustawienia_rodzica_jawnie_przekazane_dziecku_z_zachowaniem_priorytetu(monkeypatch, tmp_path):
    from localbench import autobench
    path = tmp_path / 'folder ze spacją' / 'settings.yaml'
    path.parent.mkdir()
    path.write_text('temperature: 0.37\nseed: 13\n')
    seen = {}
    def capture(**kw):
        seen.update(kw)
        return {'models': []}
    monkeypatch.setattr(autobench, 'autobench', capture)
    monkeypatch.chdir(tmp_path)
    rc = cli.main(['autobench', '--models-dir', '.', '--settings-file', 'folder ze spacją/settings.yaml',
                   '--output', str(tmp_path / 'out'), '--bench-args', '--temperature', '0.8'])
    assert rc == 0
    child_args = autobench._flatten_args(seen['bench_args'])
    child = cli.build_parser().parse_args(['run', '--layers', 'quality', *child_args])
    assert child.settings_file == str(path)
    assert child.temperature == .8


def test_cli_ustawienia_dziecka_moga_zastapic_plik_rodzica(monkeypatch, tmp_path):
    from localbench import autobench
    parent = tmp_path / 'parent.yaml'
    child = tmp_path / 'child.yaml'
    parent.write_text('seed: 13\n')
    child.write_text('seed: 55\n')
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    assert cli.main(['autobench', '--models-dir', str(tmp_path), '--settings-file', str(parent),
                     '--output', str(tmp_path / 'out'), '--bench-args', '--settings-file', str(child)]) == 0
    parsed = cli.build_parser().parse_args(['run', '--layers', 'quality',
                                           *autobench._flatten_args(seen['bench_args'])])
    assert parsed.settings_file == str(child)


@pytest.mark.parametrize('name', ['zwykly.yaml', 'ze spacją.yaml', "z'cytatem.yaml", 'w=pliku.yaml', 'żółć.yaml'])
def test_sciezki_jawnego_pliku_rodzica_przechodza_flatten(monkeypatch, tmp_path, name):
    from localbench import autobench
    path = tmp_path / name
    path.write_text('seed: 13\n', encoding='utf-8')
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    assert cli.main(['autobench', '--models-dir', str(tmp_path), '--settings-file', str(path),
                     '--output', str(tmp_path / 'out')]) == 0
    parsed = cli.build_parser().parse_args(['run', '--layers', 'quality',
                                           *autobench._flatten_args(seen['bench_args'])])
    assert parsed.settings_file == str(path)


@pytest.mark.parametrize('extra,child_seed', [([], 19), (['--seed', '31'], 31)])
def test_cli_srodowisko_i_jawny_seed_dziecka_nadpisuja_plik(monkeypatch, tmp_path, extra, child_seed):
    from localbench import autobench
    path = tmp_path / 'settings.yaml'
    path.write_text('seed: 13\n')
    monkeypatch.setenv('BENCH_SEED', '19')
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    assert cli.main(['autobench', '--models-dir', str(tmp_path), '--settings-file', str(path),
                     '--output', str(tmp_path / 'out'), '--bench-args', *extra]) == 0
    assert seen['settings'].seed == 19
    args = autobench._flatten_args(seen['bench_args'])
    monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='A')])
    captured = {}
    monkeypatch.setattr(runner, 'run_all', lambda models, settings, layers, outdir, **kw:
                        captured.update(seed=settings.seed))
    assert cli.main(['run', '--layers', 'speed', '--output', str(tmp_path), *args]) == 0
    assert captured['seed'] == child_seed


def test_zmiana_pliku_po_odczycie_rodzica_zmienia_ustawienia_dziecka(monkeypatch, tmp_path):
    """Sztuczna zmiana pliku: przekazanie ścieżki nie jest migawką ustawień."""
    from localbench import autobench
    path = tmp_path / 'settings.yaml'
    path.write_text('seed: 13\n', encoding='utf-8')
    monkeypatch.delenv('BENCH_SEED', raising=False)
    seen = {}
    def fake_autobench(**kw):
        seen['parent_seed'] = kw['settings'].seed
        path.write_text('seed: 97\n', encoding='utf-8')
        seen['args'] = autobench._flatten_args(kw['bench_args'])
        return {}
    monkeypatch.setattr(autobench, 'autobench', fake_autobench)
    assert cli.main(['autobench', '--models-dir', str(tmp_path), '--settings-file', str(path),
                     '--output', str(tmp_path / 'out')]) == 0
    monkeypatch.setattr(cli, 'load_models', lambda _: [ModelConfig(name='A')])
    monkeypatch.setattr(runner, 'run_all', lambda models, settings, *a, **kw: seen.update(child_seed=settings.seed))
    assert cli.main(['run', '--layers', 'speed', '--output', str(tmp_path), *seen['args']]) == 0
    assert (seen['parent_seed'], seen['child_seed']) == (13, 97)


def test_wzgledny_settings_file_z_bench_args_liczony_w_cwd_dziecka(monkeypatch, tmp_path):
    """Próba parsera i loadera; to nie wywołanie rzeczywistego modelu."""
    from pathlib import Path
    from localbench import autobench
    from localbench.config import load_settings
    root = Path(cli.__file__).resolve().parent.parent
    name = f'child-{tmp_path.name}.yaml'
    assert not (root / name).exists()
    parent = tmp_path / 'parent.yaml'
    parent.write_text('seed: 13\n', encoding='utf-8')
    (tmp_path / name).write_text('seed: 55\n', encoding='utf-8')
    monkeypatch.delenv('BENCH_SEED', raising=False)
    monkeypatch.chdir(tmp_path)
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    assert cli.main(['autobench', '--models-dir', '.', '--settings-file', str(parent),
                     '--output', str(tmp_path / 'out'), '--bench-args', '--settings-file', name]) == 0
    parsed = cli.build_parser().parse_args(['run', '--layers', 'quality',
                                           *autobench._flatten_args(seen['bench_args'])])
    assert parsed.settings_file == name
    assert load_settings(name).seed == 55  # katalog użytkownika
    monkeypatch.chdir(root)               # cwd używane przez run_one_bench
    assert load_settings(parsed.settings_file).seed == 42  # brak pliku -> domyślne


@pytest.mark.parametrize('before', [True, False])
def test_cli_przekazuje_settings_niezaleznie_od_pozycji_przed_lub_po_podkomendzie(monkeypatch, tmp_path, before):
    from localbench import autobench
    path = tmp_path / 'u.yaml'
    path.write_text('seed: 13\n')
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    opts = ['--settings-file', str(path)]
    cmd = ([*opts, 'autobench'] if before else ['autobench', *opts]) + [
        '--models-dir', str(tmp_path), '--output', str(tmp_path / 'out')]
    assert cli.main(cmd) == 0
    assert autobench._flatten_args(seen['bench_args']) == [f'--settings-file={path}']


def test_cli_bez_pliku_rodzica_nie_inwentyzuje_go_w_bench_args(monkeypatch, tmp_path):
    from localbench import autobench
    seen = {}
    monkeypatch.setattr(autobench, 'autobench', lambda **kw: seen.update(kw) or {})
    assert cli.main(['autobench', '--models-dir', str(tmp_path), '--output', str(tmp_path / 'out')]) == 0
    assert seen['bench_args'] == []


def test_warstwy_cli_i_walidacji_maja_ten_sam_poczatkowy_zestaw_i_typ_cli():
    from localbench import server_ctl
    assert isinstance(cli.LAYERS, list)  # zgodność istniejącego symbolu CLI
    assert tuple(cli.LAYERS) == server_ctl.LAYERS == ('speed', 'quality', 'swe')


@pytest.mark.parametrize('option', ['--settings-file', '--settings-file='])
@pytest.mark.parametrize('path', [r'C:\models\config.yaml', r'C:\folder with spaces\żółć.yaml',
                                  "/tmp/a'b settings.yaml", '/tmp/dir\\filename.yaml'])
def test_bench_args_zachowuje_osobna_sciezke_settings_jako_jeden_argument(option, path):
    from localbench import autobench
    raw = [option, path] if option == '--settings-file' else [option + path]
    parsed = cli.build_parser().parse_args(['run', '--layers', 'quality', *autobench._flatten_args(raw)])
    assert parsed.settings_file == path


def test_grupowane_opcje_i_wyrazne_cytowanie_settings_nadal_dzialaja():
    from localbench import autobench
    import shlex
    path = "/tmp/folder z apostrofem/it's config.yaml"
    args = ['--speed-runs 3', '--settings-file', shlex.quote(path), '--seed 17']
    argv = autobench._flatten_args(args)
    assert argv == ['--speed-runs', '3', '--settings-file', path, '--seed', '17']
    parsed = cli.build_parser().parse_args(['run', '--layers', 'quality', *argv])
    assert (parsed.settings_file, parsed.speed_runs, parsed.seed) == (path, 3, 17)


def test_grupowane_flagi_serwera_nie_maja_specjalnego_przetwarzania_settings():
    from localbench import autobench
    assert autobench._flatten_args(['--settings-file', 'two values'], preserve_settings=False) == [
        '--settings-file', 'two', 'values']


def test_skrot_jawnego_settings_i_bronione_flagi_w_osobnych_elementach():
    from localbench import autobench, server_ctl
    args = autobench._flatten_args(['--settings-f', r'C:\folder z\x.yaml', '--output', 'elsewhere'])
    assert args[:2] == ['--settings-f', r'C:\folder z\x.yaml']
    with pytest.raises(ValueError, match='--output'):
        server_ctl.validate_bench_args(args)


def test_bronione_opcje_po_niepelnym_settings_sa_wykrywane_przed_startem():
    from localbench import autobench, server_ctl
    argv = autobench._flatten_args(['--settings-file', '--output elsewhere'])
    assert argv == ['--settings-file', '--output', 'elsewhere']
    with pytest.raises(ValueError, match='--output'):
        server_ctl.validate_bench_args(argv)


@pytest.mark.parametrize('args', [
    ['--settings-file=config.yaml --seed 17'],
    ['--settings-file', 'config.yaml --seed 17'],
    ['--settings-file=config.yaml --output /other'],
    ['--settings-file', 'config.yaml --layers swe'],
])
def test_niejednoznaczne_polaczenie_settings_i_opcji_jest_odrzucane(args):
    from localbench import autobench
    from localbench.server_ctl import BenchManagedArgumentError
    with pytest.raises(BenchManagedArgumentError, match='niejednoznacz'):
        autobench._flatten_args(args)


def test_niejednoznacznosc_settings_cli_jest_zgloszona_przed_skanem(monkeypatch, tmp_path, capsys):
    from localbench import autobench
    monkeypatch.setattr(autobench, 'find_ggufs', lambda *a: pytest.fail('skan'))
    rc = cli.main(['autobench', '--models-dir', str(tmp_path), '--output', str(tmp_path / 'out'),
                   '--bench-args', '--settings-file=config.yaml --seed 17'])
    assert rc == 2
    assert 'niejednoznacz' in capsys.readouterr().out


def test_jawnie_cytowana_sciezka_z_podobnym_do_opcji_fragmentem(monkeypatch, tmp_path):
    import shlex
    from localbench import autobench
    path = str(tmp_path / 'folder --seed 17' / 'ustawienia.yaml')
    assert autobench._flatten_args(['--settings-file', shlex.quote(path)]) == ['--settings-file', path]
    assert autobench._flatten_args(['--settings-file=' + shlex.quote(path)]) == ['--settings-file=' + path]
