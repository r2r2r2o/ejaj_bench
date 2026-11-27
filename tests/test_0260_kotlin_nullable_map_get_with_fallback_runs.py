"""test_0260_kotlin_nullable_map_get_with_fallback_runs — wyodrębnione z tests/test_audit_kotlin_compile.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench import native_ext
import pytest

pytestmark = [pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc'), pytest.mark.toolchain]


def test_kotlin_nullable_map_get_with_fallback_runs():
    source='''fun main() {
 val m = mapOf("x" to "value")
 val v: String? = m["missing"]
 println(v?.length ?: -1)
}'''
    result=native_ext.run_kotlin(source)
    assert result['passed'],result
    assert result['output']=='-1'

