"""test_0449_f0179_both_order_conventions_square_intersection_and_difference — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_f0179_both_order_conventions_square_intersection_and_difference():
    """Świadkowie skończeni; różne kierunki składu nie zmieniają tezy ogólnej."""
    def compose(r,s):
        # Najpierw R, potem S.
        return {(a,c) for a,b in r for d,c in s if b==d}
    def transitive(r):
        return compose(r,r)<=r
    r={(0,0),(1,2)}; s={(0,1),(2,2)}
    assert transitive(r) and transitive(s)
    assert compose(r,s)=={(0,1),(1,2)} and not transitive(compose(r,s))
    assert compose(s,r)=={(0,2)} and transitive(compose(s,r))
    # Przy odwrotnej konwencji nazwy relacji można zamienić, aby otrzymać
    # ten sam kontrprzykład — nie twierdzimy, że oba kierunki dla tej pary zawodzą.
    reverse_convention=lambda left,right:compose(right,left)
    assert not transitive(reverse_convention(s,r))
    # Niezależny świadek dla różnicy relacji przechodnich.
    a={(0,1),(1,2),(0,2)}; b={(0,2)}
    assert transitive(a) and transitive(b) and not transitive(a-b)
    pairs=[(i,j) for i in range(3) for j in range(3)]
    relations=[{p for i,p in enumerate(pairs) if bits & (1<<i)} for bits in range(1<<len(pairs))]
    trans=[x for x in relations if transitive(x)]
    assert len(trans)==171
    assert all(transitive(compose(x,x)) for x in trans)
    assert all(transitive(x & y) for x in trans for y in trans)

