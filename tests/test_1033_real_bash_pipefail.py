"""test_1033_real_bash_pipefail — wyodrębnione z tests/test_registry_shard07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess

def test_real_bash_pipefail():
 result=subprocess.run(['bash','-c','(exit 7) | (exit 3) | (exit 0); echo "$?"; set -o pipefail; (exit 7) | (exit 3) | (exit 0); echo "$?"'],capture_output=True,text=True,check=True)
 assert result.stdout.splitlines()==['0','3']

