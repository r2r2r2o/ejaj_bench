"""F0044: rzeczywisty kompilator rozróżnia Kotlin Map.get od String bez null.

Kompilujemy wyłącznie zaufane, stałe świadki. Osobny test
`test_f0044_kotlin_java_platform.py` obejmuje jedno Java platform type.
"""
import pytest
from localbench import native_ext

pytestmark=pytest.mark.skipif(not native_ext.kotlinc_path(),reason='brak kotlinc')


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


def test_kotlin_nullable_map_get_with_fallback_runs():
    source='''fun main() {
 val m = mapOf("x" to "value")
 val v: String? = m["missing"]
 println(v?.length ?: -1)
}'''
    result=native_ext.run_kotlin(source)
    assert result['passed'],result
    assert result['output']=='-1'
