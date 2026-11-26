"""test_0263_java_unannotated_nullable_return_is_platform_type — wyodrębnione z tests/test_audit_kotlin_java_platform.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench import native_ext
import pytest
import shutil
import subprocess

pytestmark=pytest.mark.skipif(not (native_ext.kotlinc_path() and shutil.which('java') and shutil.which('javac')),
                              reason='brak kompilatora Kotlin/JDK')


def run(cmd):
    return subprocess.run(cmd, text=True, capture_output=True, timeout=90)


@pytest.mark.parametrize('safe', [False,True], ids=['nonnull-runtime-fails','nullable-safe-fallback'])
def test_java_unannotated_nullable_return_is_platform_type(tmp_path, safe):
    (tmp_path/'Api.java').write_text('public class Api { public static String value() { return null; } }')
    compile_java=run(['javac','-d',str(tmp_path),str(tmp_path/'Api.java')])
    assert compile_java.returncode==0,compile_java.stderr
    source=('fun main() { val value: String? = Api.value(); println(value?.length ?: -1) }' if safe
            else 'fun main() { val value: String = Api.value(); println(value.length) }')
    (tmp_path/'Main.kt').write_text(source)
    jar=tmp_path/'main.jar'
    compile_kotlin=run([native_ext.kotlinc_path(),str(tmp_path/'Main.kt'),'-classpath',str(tmp_path),'-include-runtime','-d',str(jar)])
    assert compile_kotlin.returncode==0,compile_kotlin.stderr
    result=run(['java','-cp',str(jar)+':'+str(tmp_path),'MainKt'])
    if safe:
        assert result.returncode==0,result.stderr
        assert result.stdout.strip()=='-1'
    else:
        assert result.returncode!=0
        assert 'NullPointerException' in result.stderr

