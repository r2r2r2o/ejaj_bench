"""test_1155_0045_kotlin_real_compilation_and_boundaries — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_0045_kotlin_real_compilation_and_boundaries():
    from localbench.native_ext import toolchain_status
    if not toolchain_status()['kotlin']['ok']:
        pytest.skip('brak kompilatora Kotlin/JVM')
    task = get_task('kt-when-wyrazenie')
    bad = 'fun ocena(punkty: Int): String = if(punkty >= 90) "celujacy" else "dostateczny"\nfun main() { println(ocena(95)); println(ocena(60)) }'
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0

