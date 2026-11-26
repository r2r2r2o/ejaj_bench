"""test_0567_configuration_mutants — wyodrębnione z tests/test_integracja_review_2.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_configuration_mutants():
    for key,old,new in [
       ('tool-systemd-unit','ExecStart=/usr/local/bin/api','ExecStart=/bin/true'),
       ('grpc-proto-definicja','int32 b = 2','int32 b = 1'),
       ('tool-dockerfile','USER app','USER root')]:
        t=get_task(key)
        assert old in t.solution
        assert _evaluate(t,t.solution.replace(old,new))[0] < 2/3

