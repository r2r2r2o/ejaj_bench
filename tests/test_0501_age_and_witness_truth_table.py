"""test_0501_age_and_witness_truth_table — wyodrębnione z tests/test_audit_staged_reasoning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_age_and_witness_truth_table():
 assert [c for c in range(101) if 4*c+20==2*(c+20)] == [10]
 assert [c for c in range(101) if 4*c+20==2*c+20] == [0]
 models=[]
 for culprit in 'ABC':
  statements=(culprit in 'BC',culprit!='B',culprit=='A')
  if sum(not x for x in statements)==1:
   liar='ABC'[statements.index(False)];models.append((culprit,liar))
 assert models==[('A','A'),('C','C')]
 assert [c for c,l in models if c!=l]==[]
 assert [c for c,l in models if l!='A']==['C']

