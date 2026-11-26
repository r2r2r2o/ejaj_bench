"""test_0487_age_trap_equations — wyodrębnione z tests/test_audit_replay_0257_0261.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_age_trap_equations():
    solutions=[c for c in range(101) if 4*c+20==2*c+20]
    correct=[c for c in range(101) if 4*c+20==2*(c+20)]
    assert solutions==[0] and correct==[10]

