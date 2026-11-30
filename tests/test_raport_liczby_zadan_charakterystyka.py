"""Raportowanie wyłącznie deklarowanej liczby rekordów, bez zmiany score."""
import pytest

from localbench.report import write_markdown


def fragment(tmp_path, entries):
    out = tmp_path / 'report.md'
    write_markdown({'meta': {}, 'models': entries}, str(out))
    return out.read_text(encoding='utf-8').split('## 7.')[1]


def test_mniejszy_wybrany_zestaw_nie_jest_pomijany_jako_infrastruktura(tmp_path):
    text = fragment(tmp_path, [{'name': 'A', 'quality': {'total_tasks': 1}}])
    assert 'resztę pominięto jako infrastrukturę' not in text
    assert 'maksymalna deklarowana liczba' in text.lower()
    assert 'total_tasks' in text
    assert 'aktualnym rejestrze' in text.lower()
    assert 'nie dowodzi' in text.lower()


@pytest.mark.parametrize('bad', ['nieznane', [], {}, True, -1, float('nan'), float('inf')])
def test_wadliwa_liczba_rekordow_nie_konwertuje_sie_w_wynik_lub_traceback(tmp_path, bad):
    text = fragment(tmp_path, [{'name': 'A', 'quality': {'total_tasks': bad}}])
    assert 'brak poprawnej deklaracji' in text.lower()


def test_raport_max_liczby_rekordow_nie_mowi_ze_ma_ja_kazdy_model(tmp_path):
    text = fragment(tmp_path, [{'name': 'A', 'quality': {'total_tasks': 1}},
                               {'name': 'B', 'quality': {'total_tasks': 5}}])
    assert 'maksymalna deklarowana liczba' in text.lower()
    assert '`5`' in text


@pytest.mark.parametrize('value,expected', [(0, 0), (' 5 ', 5), (5, 5)])
def test_liczby_calkowite_i_zero_pozostaja_jawne(tmp_path, value, expected):
    text = fragment(tmp_path, [{'name': 'A', 'quality': {'total_tasks': value}}])
    assert f'`{expected}`' in text
    assert 'brak poprawnej deklaracji' not in text.lower()


@pytest.mark.parametrize('layers', [None, 'speed', False, 7, ['speed', 3], {'speed': True}])
def test_raport_nie_udaje_poprawnej_listy_warstw(tmp_path, layers):
    out = tmp_path / 'report.md'
    write_markdown({'meta': {'layers': layers}, 'models': []}, str(out))
    text = out.read_text(encoding='utf-8')
    header = next(line for line in text.splitlines() if '**Warstwy:**' in line)
    assert 'niepoprawny format' in header.lower()


def test_poprawna_lista_warstw_jest_bez_zmian(tmp_path):
    out = tmp_path / 'report.md'
    write_markdown({'meta': {'layers': ['speed', 'quality']}, 'models': []}, str(out))
    text = out.read_text(encoding='utf-8')
    assert '**Warstwy:** speed, quality' in text
