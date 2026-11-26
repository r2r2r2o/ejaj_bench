"""test_1537_parts_of_speech_ambiguous_alternative_is_not_full — wyodrębnione z tests/test_shard08_powers_binding_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_parts_of_speech_ambiguous_alternative_is_not_full():
 t=get_task('pl-czesci-mowy')
 assert _evaluate(t,'szybki: przymiotnik albo przysłówek, wczoraj: przysłówek, dwa: liczebnik')[0]<1

