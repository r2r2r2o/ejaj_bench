"""Walidacja fikcyjnych ustawień; bez sieci, podprocesów i modeli."""
import math

import pytest

from localbench import cli
from localbench.config import ConfigError, load_settings


ENV = ('BENCH_TIMEOUT', 'BENCH_TEMPERATURE', 'BENCH_SEED', 'BENCH_MAX_TOKENS',
       'BENCH_ANSWER_CHARS', 'BENCH_RESULTS_DIR', 'BENCH_SWE_STEPS', 'BENCH_SWE_TEST_TIMEOUT')


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    for key in ENV:
        monkeypatch.delenv(key, raising=False)


@pytest.mark.parametrize('field', ['shuffle', 'continue_on_errors', 'reset_context_per_task'])
@pytest.mark.parametrize('value', ["'false'", '0', '[]'])
def test_pola_bool_w_yaml_musza_byc_bool(tmp_path, field, value):
    path = tmp_path / 'config.yaml'
    path.write_text(f'{field}: {value}\n')
    with pytest.raises(ConfigError, match=field):
        load_settings(str(path))


@pytest.mark.parametrize('value', ['hgh', 'false', '[]'])
def test_yaml_odrzuca_nieprawidlowy_reasoning_effort(tmp_path, value):
    path = tmp_path / 'config.yaml'
    path.write_text(f'reasoning_effort: {value}\n', encoding='utf-8')
    with pytest.raises(ConfigError, match='reasoning_effort'):
        load_settings(str(path))


@pytest.mark.parametrize('field', ['shuffle', 'continue_on_errors', 'reset_context_per_task'])
@pytest.mark.parametrize('value,expected', [('true', True), ('false', False)])
def test_bool_prawidlowy(tmp_path, field, value, expected):
    path = tmp_path / 'config.yaml'
    path.write_text(f'{field}: {value}\n')
    assert getattr(load_settings(str(path)), field) is expected


@pytest.mark.parametrize('value', ["'nie jest ziarnem'", 'false', '[]'])
def test_shuffle_seed_typ_calkowity_lub_null(tmp_path, value):
    path = tmp_path / 'config.yaml'
    path.write_text(f'shuffle_seed: {value}\n')
    with pytest.raises(ConfigError, match='shuffle_seed'):
        load_settings(str(path))


@pytest.mark.parametrize('field,value', [('timeout_s', '.inf'), ('max_tokens_quality', '.nan'),
                                         ('temperature', '.nan'), ('temperature', '.inf'),
                                         ('temperature', '-.inf')])
def test_yaml_liczba_musi_byc_skonczona_i_nie_powoduje_tracebacku(tmp_path, field, value):
    path = tmp_path / 'config.yaml'
    path.write_text(f'{field}: {value}\n')
    with pytest.raises(ConfigError, match=field):
        load_settings(str(path))


@pytest.mark.parametrize('field,value', [('BENCH_TIMEOUT', '0'), ('BENCH_MAX_TOKENS', '-5'),
    ('BENCH_ANSWER_CHARS', '-1'), ('BENCH_SWE_STEPS', '0'), ('BENCH_SWE_TEST_TIMEOUT', '-3'),
    ('BENCH_TEMPERATURE', 'nan'), ('BENCH_TEMPERATURE', 'inf')])
def test_env_nie_obchodzi_walidacji_pol(monkeypatch, field, value):
    monkeypatch.setenv(field, value)
    with pytest.raises(ConfigError):
        load_settings()


@pytest.mark.parametrize('value', ['nan', 'inf', '-inf'])
def test_cli_temperature_musi_byc_skonczona(value):
    with pytest.raises(SystemExit) as exc:
        cli.build_parser().parse_args(['run', f'--temperature={value}'])
    assert exc.value.code == 2


def test_poprawne_env_ma_pierwszenstwo_nad_yaml(monkeypatch, tmp_path):
    path = tmp_path / 'config.yaml'
    path.write_text('temperature: 0.37\nmax_tokens_quality: 20\nshuffle_seed: 7\n')
    monkeypatch.setenv('BENCH_TEMPERATURE', '0.75')
    monkeypatch.setenv('BENCH_MAX_TOKENS', '15')
    result = load_settings(str(path))
    assert (result.temperature, result.max_tokens_quality, result.shuffle_seed) == (.75, 15, 7)
    assert math.isfinite(result.temperature)


@pytest.mark.parametrize('field', ['seed', 'shuffle_seed', 'max_tokens_quality', 'concurrency'])
def test_ulamek_nie_jest_ucinany_do_liczby_calkowitej(tmp_path, field):
    path = tmp_path / 'config.yaml'
    path.write_text(f'{field}: 2.75\n')
    with pytest.raises(ConfigError, match=field):
        load_settings(str(path))


def test_poprawna_calosc_float_w_yaml_jest_akceptowana(tmp_path):
    path = tmp_path / 'config.yaml'
    path.write_text('shuffle_seed: 7.0\n')
    assert load_settings(str(path)).shuffle_seed == 7


def test_run_odmawia_blednego_env_przed_runnerem(monkeypatch, tmp_path, capsys):
    from localbench import runner
    monkeypatch.setenv('BENCH_MAX_TOKENS', '-5')
    models = tmp_path / 'models.yaml'
    models.write_text('models:\n  - name: fikcja\n')
    def forbidden(*args, **kw): pytest.fail('nie wolno uruchomić runnera')
    monkeypatch.setattr(runner, 'run_all', forbidden)
    rc = cli.main(['run', '--models-file', str(models), '--layers', 'quality',
                   '--output', str(tmp_path / 'out')])
    assert rc == 2
    assert 'BENCH_MAX_TOKENS' in capsys.readouterr().out


@pytest.mark.parametrize('flag', ['--swe-steps', '--max-tokens-cap'])
@pytest.mark.parametrize('value', ['0', '-1'])
def test_cli_budzet_i_limit_musza_byc_dodatnie(flag, value):
    from localbench.cli import build_parser
    with pytest.raises(SystemExit) as exc:
        build_parser().parse_args(['run', flag, value])
    assert exc.value.code == 2


@pytest.mark.parametrize('flag', ['--swe-steps', '--max-tokens-cap'])
def test_cli_dodatni_budzet_i_limit_sa_akceptowane(flag):
    from localbench.cli import build_parser
    args = build_parser().parse_args(['run', flag, '1'])
    assert getattr(args, flag[2:].replace('-', '_')) == 1


@pytest.mark.parametrize('text', ['false\n', '0\n', "''\n", '[]\n'])
def test_falsy_korzen_yaml_nie_jest_pusta_mapa(text, tmp_path):
    from localbench.config import ConfigError, load_settings
    path = tmp_path / 'falsy-settings.yaml'
    path.write_text(text, encoding='utf-8')
    with pytest.raises(ConfigError, match='mapa'):
        load_settings(str(path))


@pytest.mark.parametrize('text', ['', 'null\n', '{}\n'])
def test_pusty_plik_null_lub_mapa_nadal_ma_domyslne_ustawienia(text, tmp_path):
    from localbench.config import load_settings
    path = tmp_path / 'settings.yaml'
    path.write_text(text, encoding='utf-8')
    assert load_settings(str(path)) == load_settings(None)


@pytest.mark.parametrize('bad', [b'temperature: [\n', b'\xff\n'])
def test_uszkodzony_settings_zglasza_configerror_z_nazwa_pliku(bad, tmp_path):
    from localbench.config import ConfigError, load_settings
    path = tmp_path / 'bad-settings.yaml'
    path.write_bytes(bad)
    with pytest.raises(ConfigError, match='bad-settings.yaml'):
        load_settings(str(path))


def test_katalog_zamiast_settings_zglasza_configerror(tmp_path):
    from localbench.config import ConfigError, load_settings
    with pytest.raises(ConfigError, match=tmp_path.name):
        load_settings(str(tmp_path))


def test_cli_autobench_bledny_settings_przed_skanem(monkeypatch, tmp_path, capsys):
    from localbench import autobench, cli
    path = tmp_path / 'bad.yaml'
    path.write_text('temperature: [\n', encoding='utf-8')
    monkeypatch.setattr(autobench, 'find_ggufs', lambda *a: pytest.fail('skan'))
    assert cli.main(['autobench', '--settings-file', str(path), '--models-dir', str(tmp_path)]) == 2
    assert 'bad.yaml' in capsys.readouterr().out


@pytest.mark.parametrize('raw', [b'- name: test\n', b'string\n', b'true\n', b'models: [\n', b'\xff'])
def test_uszkodzony_models_zglasza_configerror_z_nazwa_pliku(raw, tmp_path):
    from localbench.config import ConfigError, load_models
    path = tmp_path / 'bad-models.yaml'
    path.write_bytes(raw)
    with pytest.raises(ConfigError, match='bad-models.yaml'):
        load_models(str(path))


def test_cli_run_uszkodzona_lista_modeli_zwroci_blad_przed_benchmarkiem(tmp_path, capsys):
    from localbench import cli
    path = tmp_path / 'bad-models.yaml'
    path.write_text('- name: test\n', encoding='utf-8')
    assert cli.main(['run', '--models-file', str(path), '--layers', 'speed', '--dry-run']) == 2
    assert 'bad-models.yaml' in capsys.readouterr().out


def test_literowka_nieznanego_klucza_jest_nadal_pomijana(tmp_path, monkeypatch):
    from localbench.config import load_settings
    monkeypatch.delenv('BENCH_TEMPERATURE', raising=False)
    path = tmp_path / 'literowka.yaml'
    path.write_text('temperatur: 0.7\n', encoding='utf-8')
    assert load_settings(str(path)).temperature == load_settings(None).temperature


@pytest.mark.parametrize('text', ['123: 1\n', 'true: 1\n', 'null: 1\n'])
def test_nietekstowy_klucz_settings_jest_bledem_konfiguracji(tmp_path, text):
    from localbench.config import ConfigError, load_settings
    path = tmp_path / 'zly-klucz.yaml'
    path.write_text(text, encoding='utf-8')
    with pytest.raises(ConfigError, match='zly-klucz.yaml'):
        load_settings(str(path))


@pytest.mark.parametrize('text', [
    '__dict__:\n  seed: nie-liczba\n  temperature: .nan\n',
    '__class__: 3\n',
    '__dataclass_fields__: null\n',
])
def test_settings_nie_modyfikuje_atrybutow_specjalnych(tmp_path, text):
    from localbench.config import ConfigError, load_settings
    path = tmp_path / 'zarezerwowane.yaml'
    path.write_text(text, encoding='utf-8')
    with pytest.raises(ConfigError, match='zarezerwowane.yaml'):
        load_settings(str(path))

