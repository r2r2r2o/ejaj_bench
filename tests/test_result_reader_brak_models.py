"""Uszkodzone raporty są odrzucane przed generowaniem i bez tracebacku."""
import json
import pytest
from localbench import cli
from proc_zegar import zegar


@pytest.mark.parametrize('command', ['report', 'answers'])
@pytest.mark.parametrize('payload', [{}, {'metadata': {'source': 'demo'}}])
def test_brak_models_nie_powoduje_tracebacku(command, payload, tmp_path, capsys):
    source = tmp_path / 'bad.json'
    source.write_text(json.dumps(payload), encoding='utf-8')
    rc = cli.main([command, str(source)])
    output = capsys.readouterr().out
    assert rc == 2
    assert 'models' in output and 'BŁĄD' in output
    assert not list(tmp_path.glob('*.md'))
    assert not list(tmp_path.glob('*.csv'))


def test_pusta_lista_models_jest_dopuszczalna(tmp_path):
    source = tmp_path / 'empty.json'
    source.write_text('{"models": []}', encoding='utf-8')
    assert cli._wczytaj_wynik(str(source)) == {'models': []}


@pytest.mark.parametrize('command', ['report', 'answers'])
@pytest.mark.parametrize('meta', [None, 'tekst', [], False, 5])
def test_nieobiektowe_meta_zwraca_blad_bez_artefaktow(command, meta, tmp_path, capsys):
    source = tmp_path / 'bad.json'
    source.write_text(json.dumps({'meta': meta, 'models': []}), encoding='utf-8')
    rc = cli.main([command, str(source)])
    output = capsys.readouterr().out
    assert rc == 2 and 'meta' in output and 'BŁĄD' in output
    assert not list(tmp_path.glob('*.md')) and not list(tmp_path.glob('*.csv'))


def test_pominiete_i_puste_meta_sa_dopuszczalne(tmp_path):
    for value in ({'models': []}, {'meta': {}, 'models': []}):
        source = tmp_path / 'ok.json'; source.write_text(json.dumps(value), encoding='utf-8')
        assert cli._wczytaj_wynik(str(source)) == value


@pytest.mark.parametrize('command', ['report', 'answers'])
def test_plik_z_blednym_meta_przez_faktyczne_cli(command, tmp_path):
    import subprocess
    import sys
    source = tmp_path / 'bad.json'
    source.write_text('{"models": [], "meta": null}', encoding='utf-8')
    proc = subprocess.run([sys.executable, '-m', 'localbench', command, str(source)],
                          capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 2
    assert 'meta' in proc.stdout and 'Traceback' not in proc.stderr
    assert not list(tmp_path.glob('*.md')) and not list(tmp_path.glob('*.csv'))


@pytest.mark.parametrize('command', ['report', 'answers'])
@pytest.mark.parametrize('alias', ['same', 'symlink', 'hardlink'])
def test_odmowa_nadpisania_wejscia_przez_wyjscie(command, alias, tmp_path):
    import os
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'
    source.write_text('{"meta": {}, "models": []}', encoding='utf-8')
    before = source.read_bytes()
    target = tmp_path / 'alias.md'
    if alias == 'same':
        target = source
    elif alias == 'symlink':
        try: target.symlink_to(source.name)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    else:
        try: os.link(source, target)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    argv = [sys.executable, '-m', 'localbench', command, str(source), '--out', str(target)]
    if command == 'answers':
        argv += ['--csv', str(tmp_path / 'inny.csv')]
    p = subprocess.run(argv, capture_output=True, text=True, timeout=30)
    assert p.returncode == 2, (p.stdout, p.stderr)
    assert 'Traceback' not in p.stderr and 'koliz' in p.stdout.lower()
    assert source.read_bytes() == before
    assert not (tmp_path / 'inny.csv').exists()


@pytest.mark.parametrize('alias', ['same', 'symlink', 'hardlink', 'future_symlink'])
def test_answers_odmawia_kolizji_dwoch_wyjsc_zanim_powstana(tmp_path, alias):
    import os
    import subprocess
    import sys
    source = tmp_path / 'wynik.json'; source.write_text('{"models": []}', encoding='utf-8')
    md, csv = tmp_path / 'raport.md', tmp_path / 'dane.csv'
    if alias == 'same':
        csv = md
    elif alias in ('symlink', 'future_symlink'):
        if alias == 'symlink': md.write_text('oryginał', encoding='utf-8')
        try: csv.symlink_to(md.name)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    else:
        md.write_text('oryginał', encoding='utf-8')
        try: os.link(md, csv)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    initial = md.read_bytes() if md.exists() else None
    p = subprocess.run([sys.executable, '-m', 'localbench', 'answers', str(source),
                        '--out', str(md), '--csv', str(csv)], capture_output=True, text=True, timeout=zegar(30))
    assert p.returncode == 2, (p.stdout, p.stderr)
    assert 'koliz' in p.stdout.lower() and 'Traceback' not in p.stderr
    assert (md.read_bytes() if md.exists() else None) == initial
    assert source.read_text(encoding='utf-8') == '{"models": []}'


def test_answers_odmawia_csv_jako_wejscia_przed_zapisem_md(tmp_path):
    from localbench import cli
    source = tmp_path / 'wynik.json'; source.write_text('{"models": []}', encoding='utf-8')
    md = tmp_path / 'raport.md'
    rc = cli.main(['answers', str(source), '--out', str(md), '--csv', str(source)])
    assert rc == 2 and not md.exists()
    assert source.read_text(encoding='utf-8') == '{"models": []}'


def test_report_dopuszcza_nowy_katalog_i_rozne_sciezki(tmp_path):
    from localbench import cli
    source = tmp_path / 'wynik.json'; source.write_text('{"models": []}', encoding='utf-8')
    out = tmp_path / 'nowy' / 'report.md'
    assert cli.main(['report', str(source), '--out', str(out)]) == 0
    assert out.is_file() and source.read_text(encoding='utf-8') == '{"models": []}'


def test_kontrola_sciezek_fail_closed_przy_braku_tozsamosci(tmp_path, monkeypatch):
    from localbench.result_reader import _sprawdz_niekolidujace_sciezki
    from pathlib import Path
    source = tmp_path / 'input'; source.write_text('z', encoding='utf-8')
    original = Path.stat
    def fake_stat(self, *args, **kwargs):
        info = original(self, *args, **kwargs)
        if self == source:
            from types import SimpleNamespace
            return SimpleNamespace(st_ino=0, st_dev=info.st_dev)
        return info
    with monkeypatch.context() as m:
        m.setattr(Path, 'stat', fake_stat)
        with pytest.raises(ValueError, match='nie można sprawdzić'):
            _sprawdz_niekolidujace_sciezki([str(source), str(tmp_path / 'other')])


def test_kontrola_sciezek_fail_closed_przy_niedostepnych_metadanych(tmp_path, monkeypatch):
    from localbench.result_reader import _sprawdz_niekolidujace_sciezki
    from pathlib import Path
    def fail(*args, **kwargs): raise PermissionError('syntetyczny')
    with monkeypatch.context() as m:
        m.setattr(Path, 'resolve', fail)
        with pytest.raises(ValueError, match='nie można sprawdzić'):
            _sprawdz_niekolidujace_sciezki([str(tmp_path / 'a'), str(tmp_path / 'b')])


def test_answers_errors_only_nie_zapisuje_i_nie_sprawdza_nieuzywanych_wyjsc(tmp_path):
    from localbench import cli
    source = tmp_path / 'input.json'; source.write_text('{"models": []}', encoding='utf-8')
    before = source.read_bytes()
    rc = cli.main(['answers', str(source), '--errors-only', '--out', str(source), '--csv', str(source)])
    assert rc == 0 and source.read_bytes() == before


def test_answers_dopuszcza_rozne_nowe_katalogi(tmp_path):
    from localbench import cli
    source = tmp_path / 'input.json'; source.write_text('{"models": []}', encoding='utf-8')
    md, csv = tmp_path / 'nowe1' / 'report.md', tmp_path / 'nowe2' / 'details.csv'
    assert cli.main(['answers', str(source), '--out', str(md), '--csv', str(csv)]) == 0
    assert md.is_file() and csv.is_file()
    assert source.read_text(encoding='utf-8') == '{"models": []}'


def test_alias_przez_symboliczny_katalog_rodzica(tmp_path):
    from localbench import cli
    directory = tmp_path / 'a'; directory.mkdir()
    source = directory / 'input.json'; source.write_text('{"models": []}', encoding='utf-8')
    alias = tmp_path / 'b'
    try: alias.symlink_to(directory, target_is_directory=True)
    except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    assert cli.main(['report', str(source), '--out', str(alias / 'input.json')]) == 2
    assert source.read_text(encoding='utf-8') == '{"models": []}'


@pytest.mark.parametrize('command', [['report'], ['answers'], ['answers', '--errors-only']])
@pytest.mark.parametrize('kind', ['deep', 'huge_int'])
def test_wadliwa_zlozonosc_json_wskazuje_plik_bez_tracebacku(tmp_path, command, kind):
    import os
    import subprocess
    import sys
    source = tmp_path / 'wejscie.json'
    if kind == 'deep':
        # CPython 3.13 może odkodować 3000 mimo limitu rekursji 1000.
        source.write_text('{"models": [], "nested":' + '[' * 12000 + '0' + ']' * 12000 + '}', encoding='utf-8')
    else:
        source.write_text('{"models": [], "nested":' + '1' * 5000 + '}', encoding='utf-8')
    env = {**os.environ, 'PYTHONINTMAXSTRDIGITS': '4300'}
    p = subprocess.run([sys.executable, '-m', 'localbench', command[0], str(source), *command[1:]],
                       capture_output=True, text=True, timeout=zegar(30), env=env)
    assert p.returncode == 2, (p.stdout, p.stderr[-500:])
    assert 'BŁĄD' in p.stdout and str(source) in p.stdout
    assert 'Traceback' not in p.stderr and '1' * 100 not in p.stdout
    assert not list(tmp_path.glob('*.md')) and not list(tmp_path.glob('*.csv'))


def test_errors_only_ostrzega_o_pominietym_kluczu_nie_zmieniajac_listy(tmp_path, capsys):
    from localbench import cli
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': 'valid-task', 'error': True}, {'error': True}, {'key': None, 'error': True},
        {'key': 'ignored', 'error': False}]}}]}), encoding='utf-8')
    assert cli.main(['answers', str(source), '--errors-only']) == 0
    output = capsys.readouterr().out
    assert '2' in output and 'rekord' in output.lower() and 'klucz' in output.lower()
    assert 'niekompletn' in output.lower()
    assert 'Zadania z błędem infrastruktury (1)' in output
    assert '--task valid-task' in output and 'ignored' not in output


def test_errors_only_wylacznie_brakujace_klucze_nie_twierdzi_ze_nic_do_zrobienia(tmp_path, capsys):
    from localbench import cli
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'key': k, 'error': True} for k in (None, False, 0, '', [], {})]}}]}), encoding='utf-8')
    assert cli.main(['answers', str(source), '--errors-only']) == 0
    output = capsys.readouterr().out
    assert '6' in output and 'rekord' in output.lower() and 'niekompletn' in output.lower()
    assert 'nic do dokończenia' not in output and '--task' not in output


def test_errors_only_brak_klucza_i_sygnal_sse_jednoczesnie(tmp_path, capsys):
    from localbench import cli
    source = tmp_path / 'wynik.json'
    source.write_text(json.dumps({'models': [{'quality': {'tasks': [
        {'error': True, 'channel_b_sse_error_event': True}]}}]}), encoding='utf-8')
    assert cli.main(['answers', str(source), '--errors-only']) == 0
    output = capsys.readouterr().out
    assert 'SSE' in output and 'niekompletn' in output.lower()
    assert 'Brak zadań sklasyfikowanych z błędem infrastruktury' not in output


@pytest.mark.parametrize('mode', ['out_input', 'json_input', 'outputs_same', 'outputs_symlink', 'outputs_hardlink'])
def test_merge_odmawia_kolizji_przed_zapisem(mode, tmp_path, monkeypatch):
    import os
    from localbench import cli
    first = tmp_path / 'a.json'; second = tmp_path / 'b.json'
    first.write_text('{"models": []}', encoding='utf-8'); second.write_text('{"models": []}', encoding='utf-8')
    before = (first.read_bytes(), second.read_bytes())
    md, output_json = tmp_path / 'output.md', tmp_path / 'output.json'
    if mode == 'out_input': md = second
    elif mode == 'json_input': output_json = first
    elif mode == 'outputs_same': md = output_json
    elif mode == 'outputs_symlink':
        try: md.symlink_to(output_json.name)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    elif mode == 'outputs_hardlink':
        output_json.write_text('sentinel', encoding='utf-8')
        try: os.link(output_json, md)
        except (OSError, NotImplementedError) as exc: pytest.skip(str(exc))
    old_out = output_json.read_bytes() if output_json.exists() else None
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *args: None)
    rc = cli.main(['merge', str(first), str(second), '--allow-legacy',
                   '--out', str(md), '--json-out', str(output_json)])
    assert rc == 2
    assert (first.read_bytes(), second.read_bytes()) == before
    assert (output_json.read_bytes() if output_json.exists() else None) == old_out
    if not md.is_symlink() and mode not in ('out_input', 'outputs_hardlink'):
        assert not md.exists()


def test_merge_dopuszcza_powtorzone_wejscie_gdy_wyjscia_sa_oddzielne(tmp_path, monkeypatch):
    from localbench import cli
    source = tmp_path / 'source.json'; source.write_text('{"models": []}', encoding='utf-8')
    out, md = tmp_path / 'out.json', tmp_path / 'out.md'
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *args: None)
    assert cli.main(['merge', str(source), str(source), '--allow-legacy',
                     '--out', str(md), '--json-out', str(out)]) == 0
    assert source.read_text(encoding='utf-8') == '{"models": []}'
    assert md.is_file() and json.loads(out.read_text(encoding='utf-8'))['models'] == []


def test_merge_kolizja_w_rzeczywistym_cli_nie_nadpisuje_pliku(tmp_path):
    import subprocess
    import sys
    source = tmp_path / 'wejscie.json'; source.write_text('{"models": []}', encoding='utf-8')
    md = tmp_path / 'report.md'
    p = subprocess.run([sys.executable, '-m', 'localbench', 'merge', str(source), '--allow-legacy',
                        '--out', str(md), '--json-out', str(source)], capture_output=True, text=True, timeout=zegar(40))
    assert p.returncode == 2 and 'koliz' in p.stdout.lower() and 'Traceback' not in p.stderr
    assert source.read_text(encoding='utf-8') == '{"models": []}' and not md.exists()
