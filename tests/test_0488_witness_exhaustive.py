"""test_0488_witness_exhaustive — wyodrębnione z tests/test_audit_replay_0257_0261.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_witness_exhaustive():
    rows=[]
    for culprit in 'ABC':
        statements=(culprit in 'BC',culprit!='B',culprit=='A')
        liars=[p for p,truth in zip('ABC',statements) if not truth]
        if len(liars)==1:rows.append((culprit,liars[0]))
    assert rows==[('A','A'),('C','C')]

