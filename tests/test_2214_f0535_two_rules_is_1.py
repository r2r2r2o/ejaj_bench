"""test_2214_f0535_two_rules_is_1 — wyodrębnione z tests/test_shard10_f0535_two_rules.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-wyjatek-w-destruktorze")


NEG = (
    "Dwie reguły: ucieczka z noexcept (nie rzuca) kończy proces (terminate, "
    "zakończeniu) także bez wcześniejszego wyjątku; destruktor rzucający w "
    "trakcie odwracania stosu (unwinding, dwa wyjątki, drugi wyjątek, podwójn) "
    "też terminate. Poprawka: try/catch z połknięciem (połyk, złap) i jawny "
    "close/commit; sprzątanie noexcept."
)


def test_f0535_two_rules_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

