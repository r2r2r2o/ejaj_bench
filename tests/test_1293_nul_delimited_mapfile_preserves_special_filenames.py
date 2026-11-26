"""test_1293_nul_delimited_mapfile_preserves_special_filenames — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import subprocess

def test_nul_delimited_mapfile_preserves_special_filenames(tmp_path):
    for name in ('line\nbreak.txt','space name.txt','--odd.txt'):
        (tmp_path/name).touch()
    script="mapfile -d '' -t arr < <(find . -maxdepth 1 -type f -print0); printf '%s\\0' \"${arr[@]}\""
    p=subprocess.run(['bash','-c',script],cwd=tmp_path,capture_output=True,check=True)
    assert set(p.stdout.split(b'\0')[:-1])=={b'./line\nbreak.txt',b'./space name.txt',b'./--odd.txt'}

