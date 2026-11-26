"""test_1329_structured_clone_function_throws_in_real_node — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess
import pytest

def test_structured_clone_function_throws_in_real_node():
    import shutil,subprocess
    if not shutil.which('node'):
        pytest.skip('brak Node')
    p=subprocess.run(['node','-e',"try { structuredClone({fn:()=>{}}); process.exit(2); } catch(e) {console.log(e.name)}"],capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.strip()=='DataCloneError'

