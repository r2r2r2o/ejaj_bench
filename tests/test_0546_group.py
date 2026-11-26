"""test_0546_group — wyodrębnione z tests/test_group_0218_0220.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_group():
    size = get_task('llm-rozmiar-vs-jakosc')
    good = 'Bez nazw modeli, pomiarów i zadań nie da się jednoznacznie wybrać: 3B Q8 może być szybszy lub lepszy w wyspecjalizowanej domenie niż starszy 7B Q4. Oba zwykle mieszczą się w 16 GB RAM; jakość i tok/s trzeba zmierzyć na docelowym CPU.'
    assert _evaluate(size, good)[0] == 1
    assert _evaluate(size, size.solution)[0] == 1
    assert _evaluate(size, size.prompt)[0] < .5
    unit = get_task('tool-systemd-unit')
    bad = '```ini\n[Unit]\nAfter=network-online.target\n[Service]\nRestart=on-failure\n[Install]\nWantedBy=multi-user.target\n```'
    assert _evaluate(unit, bad)[0] < 2/3
    assert _evaluate(unit, unit.solution)[0] == 1
    assert _evaluate(unit, unit.solution.replace('ExecStart=/usr/local/bin/api', 'ExecStart=/bin/true'))[0] < 2/3
    proto = get_task('grpc-proto-definicja')
    bad = 'syntax = "proto3"; message Liczby { string a = 1; string b = 2; } message Wynik { int32 roznica = 1; } service Kalkulator { rpc Odejmij (Wynik) returns (Liczby); }'
    assert _evaluate(proto, bad)[0] < 2/3
    assert _evaluate(proto, proto.solution)[0] == 1
    assert _evaluate(proto, proto.solution.replace('int32 b = 2','int32 b = 1'))[0] < 2/3
    for t in (unit, proto): assert _evaluate(t, t.prompt)[0] < .5

