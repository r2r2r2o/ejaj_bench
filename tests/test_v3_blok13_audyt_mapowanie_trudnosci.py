"""Dane analityczne są opcjonalne i nie są importowanym kodem."""
from shutil import copyfile

from tools import v3_audyt


def test_audyt_trudnosci_nie_importuje_pliku_sesji(tmp_path, v3_notes_documents):
    for name in ('kolejka.json', 'ocena_trudnosci.json'):
        copyfile(v3_notes_documents / name, tmp_path / name)
    (tmp_path / 'trudnosc.py').write_text('raise AssertionError("wykonano plik sesji")\n',
                                         encoding='utf-8')
    assert v3_audyt.main(notes=tmp_path) == 0


def test_jawny_katalog_bez_danych_nie_przechodzi_audytu(tmp_path):
    assert v3_audyt.main(notes=tmp_path) == 1
