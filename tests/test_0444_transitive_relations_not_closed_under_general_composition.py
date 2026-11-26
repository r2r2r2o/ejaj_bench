"""test_0444_transitive_relations_not_closed_under_general_composition — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_transitive_relations_not_closed_under_general_composition():
    r={(0,0),(1,2)};s={(0,1),(2,2)}
    def transitive(rel):
        return all((a,d) in rel for a,b in rel for c,d in rel if b==c)
    composed={(a,d) for a,b in r for c,d in s if b==c}
    assert transitive(r) and transitive(s)
    assert composed=={(0,1),(1,2)} and not transitive(composed)

