"""test_1571_bash_pipefail_rightmost_and_exit_trap — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess

def test_bash_pipefail_rightmost_and_exit_trap():
 p=subprocess.run(['bash','--noprofile','--norc','-c',"set -o pipefail; (exit 3) | (exit 7) | true; echo $?"],capture_output=True,text=True)
 assert p.stdout.strip()=='7'
 p=subprocess.run(['bash','--noprofile','--norc','-c',"trap 'echo cleanup; exit 0' EXIT; true"],capture_output=True,text=True)
 assert p.stdout.splitlines()==['cleanup']

