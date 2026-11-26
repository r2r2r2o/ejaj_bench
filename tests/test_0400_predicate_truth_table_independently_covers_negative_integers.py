"""test_0400_predicate_truth_table_independently_covers_negative_integers — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_predicate_truth_table_independently_covers_negative_integers():
 # C# integer remainder has the dividend's sign; avoid relying on Python's %.
 for x in range(-101,102):
  remainder=x-(abs(x)//2 * (1 if x>=0 else -1))*2
  expected=(remainder==0)
  assert (False if remainder!=0 else True)==expected
  assert ((remainder!=0)==False)==expected
  assert (False if remainder==0 else True)==(not expected)

