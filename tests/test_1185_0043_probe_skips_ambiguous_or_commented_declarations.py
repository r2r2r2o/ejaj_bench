"""test_1185_0043_probe_skips_ambiguous_or_commented_declarations — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0043_probe_skips_ambiguous_or_commented_declarations():
    from localbench.native_ext import _kotlin_null_probe
    src = get_task('kt-null-safety').solution
    assert _kotlin_null_probe(src) is not None
    assert _kotlin_null_probe(src + '\n// val a: String? = null') is not None
    assert _kotlin_null_probe(src + '\nval a: String? = null') is None
    assert _kotlin_null_probe('''val message = """
val a: String? = null
val b: String? = "kot"
"""''') is None

