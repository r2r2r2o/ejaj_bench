"""test_1403_nullish_and_eventloop_independent_node_semantics — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess
import pytest

def test_nullish_and_eventloop_independent_node_semantics():
    import shutil,subprocess
    if not shutil.which('node'):
        pytest.skip('brak lokalnego Node')
    script="""console.log(JSON.stringify([0 ?? 0,0 || 0,' ' ?? 5,' ' || 5,0 ?? 5,0 || 5]));
console.log('A'); setTimeout(()=>console.log('D'),0); Promise.resolve().then(()=>console.log('C')); console.log('B');"""
    p=subprocess.run(['node','-e',script],capture_output=True,text=True,timeout=10,check=True)
    assert p.stdout.splitlines()==['[0,0," "," ",0,5]','A','B','C','D']

