"""test_1583_rpc_dataframe_and_series_round_trip — wyodrębnione z tests/test_shard08_rpc_open_proxy_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from typing import Any, cast
from localbench.rpc_grader import _decode, _encode, _encode_arg, _Session
import pandas as pd
import pytest
import types

def _session():
    return cast(_Session, types.SimpleNamespace(
        snapshots={}, keep_list=lambda x: x, tracked_list=lambda x: x,
        log_capture=lambda start=False: [], sql_trace=lambda *a, **k: [],
        function_proxy=lambda name: (lambda *a, **k: None), bind_function=lambda *a: None))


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

