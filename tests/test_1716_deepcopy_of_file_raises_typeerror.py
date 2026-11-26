"""test_1716_deepcopy_of_file_raises_typeerror — wyodrębnione z tests/test_shard09_f0419_deepcopy_memo.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy

def test_deepcopy_of_file_raises_typeerror(tmp_path):
    with (tmp_path / 'file.txt').open('w', encoding='utf-8') as file:
        try:
            copy.deepcopy(file)
        except TypeError:
            return
    raise AssertionError('deepcopy pliku powinno rzucić TypeError')

