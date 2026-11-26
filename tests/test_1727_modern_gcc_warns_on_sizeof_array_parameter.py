"""test_1727_modern_gcc_warns_on_sizeof_array_parameter — wyodrębnione z tests/test_shard09_f0422_sizeof_warning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
import shutil
import subprocess

def test_modern_gcc_warns_on_sizeof_array_parameter(tmp_path):
    if not shutil.which('gcc'):
        pytest.skip('brak gcc')
    src = tmp_path / 's.c'
    src.write_text('#include <stdio.h>\nvoid f(int tab[]) {\n'
                   '    printf("%zu\\n", sizeof(tab) / sizeof(tab[0]));\n}\n')
    proc = subprocess.run(['gcc', '-Wall', '-fsyntax-only', str(src)],
                          capture_output=True, text=True, timeout=60)
    assert 'Wsizeof-array' in proc.stderr

