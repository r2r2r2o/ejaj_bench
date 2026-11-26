"""test_0448_small_exhaustive_transitive_squares_and_general_composition — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_small_exhaustive_transitive_squares_and_general_composition():
    """Independent finite model: enumerate all relations on three elements."""
    pairs=[(i,j) for i in range(3) for j in range(3)]
    def compose(r,s):
        return {(a,d) for a,b in r for c,d in s if b==c}
    relations=[{p for i,p in enumerate(pairs) if mask & (1<<i)} for mask in range(1<<len(pairs))]
    transitive=[r for r in relations if compose(r,r)<=r]
    assert len(transitive)==171
    assert all(compose(compose(r,r),compose(r,r))<=compose(r,r) for r in transitive)
    assert any(not compose(compose(r,s),compose(r,s))<=compose(r,s)
               for r in transitive for s in transitive)

