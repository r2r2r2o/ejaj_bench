"""test_0010_one_replace_leaves_mixed_generation — wyodrębnione z tests/test_audit_atomic_files.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import os

def test_one_replace_leaves_mixed_generation(tmp_path):
    a=tmp_path/'a';b=tmp_path/'b';an=tmp_path/'a.new';bn=tmp_path/'b.new'
    for path,value in ((a,'oldA'),(b,'oldB'),(an,'newA'),(bn,'newB')):path.write_text(value)
    os.replace(an,a)
    assert (a.read_text(),b.read_text())==('newA','oldB')
    assert bn.read_text()=='newB'

