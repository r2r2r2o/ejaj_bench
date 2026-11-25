"""Test plików gradera RPC w procesie rodzica, bez uruchamiania workera."""
import types
from typing import Any, cast

import pandas as pd
import pytest
from localbench.rpc_grader import _Session, _decode, _encode, _encode_arg, _wykonaj_testy_w_rodzicu


def _session():
    return cast(_Session, types.SimpleNamespace(
        snapshots={}, keep_list=lambda x: x, tracked_list=lambda x: x,
        log_capture=lambda start=False: [], sql_trace=lambda *a, **k: [],
        function_proxy=lambda name: (lambda *a, **k: None), bind_function=lambda *a: None))


def test_fixture_reads_follow_writes_in_text_and_binary_mode(tmp_path):
    (tmp_path / 'real.txt').write_text('DYSK', encoding='utf-8')
    code = '''
d = open('fx.txt').read()
assert d == 'PAMIEC', d
b = open('fx.txt', 'rb').read()
assert isinstance(b, bytes), type(b)
assert b == 'PAMIEC'.encode(), b
assert open('fx.txt', encoding='utf-8').read() == 'PAMIEC'
open('fx.txt', 'w').write('NOWA')
assert open('fx.txt').read() == 'NOWA'
open('fx.txt', 'a').write('+')
assert open('fx.txt', 'rb').read() == b'NOWA+'
open('fx.txt', mode='w').write('M')
import os
os.makedirs('sub', exist_ok=True)
open('sub/fx.txt', 'w').write('POD')
assert open('sub/fx.txt').read() == 'POD'
assert open('real.txt').read() == 'DYSK'
from pathlib import Path
assert open(Path('real.txt')).read() == 'DYSK'
assert Path('fx.txt').read_text(encoding='utf-8') == 'M'
fd = os.open('real.txt', os.O_RDONLY)
f = open(fd)
assert f.read() == 'DYSK'
f.close()
'''
    n, err = _wykonaj_testy_w_rodzicu(code, _session(), {'fx.txt': 'PAMIEC'}, str(tmp_path))
    assert err == '', err
    assert n == 11, n
    # Zapisy gołej nazwy trafiły do prawdziwych plików w tmpdir.
    assert (tmp_path / 'fx.txt').read_text(encoding='utf-8') == 'M'
    assert (tmp_path / 'sub' / 'fx.txt').read_text(encoding='utf-8') == 'POD'


@pytest.mark.parametrize('kind', ['df', 'series'])
def test_rpc_dataframe_and_series_round_trip(kind):
    frame = pd.DataFrame({'total': [4, 11]}, index=pd.Index(['North', 'South'], name='region'))
    value = frame if kind == 'df' else frame['total']
    worker: Any = types.SimpleNamespace(handle=lambda _: 1)
    for encoded in (_encode_arg(value), _encode(value, worker)):
        assert encoded['t'] == kind
        decoded = _decode(encoded, _session())
        if kind == 'df':
            pd.testing.assert_frame_equal(decoded, value)
        else:
            pd.testing.assert_series_equal(decoded, value)
