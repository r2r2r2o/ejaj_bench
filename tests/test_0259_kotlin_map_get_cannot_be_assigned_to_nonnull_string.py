"""test_0259_kotlin_map_get_cannot_be_assigned_to_nonnull_string — wyodrębnione z tests/test_audit_kotlin_compile.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench import native_ext
import pytest

pytestmark = [pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc'), pytest.mark.toolchain]


def test_kotlin_map_get_cannot_be_assigned_to_nonnull_string():
    source='''fun main() {
 val m = mapOf("x" to "value")
 val v: String = m["missing"]
 println(v.length)
}'''
    result=native_ext.run_kotlin(source)
    assert result['stage']=='kompilacja'
    assert not result['passed']
    assert 'String?' in result['output'],result

