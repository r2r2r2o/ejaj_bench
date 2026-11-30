"""B150: ostrzeżenie o trybie pliku, bez twierdzeń o platformach/ACL."""
from pathlib import Path
from localbench.result_store import zapisz_json_atomowo


def test_dokumentacja_trybu_i_replace():
 root=Path(__file__).resolve().parents[1]
 text=(root/'README.md').read_text(encoding='utf-8').lower()
 assert 'umask' in text and 'nie zachowuje uprawnień' in text
 assert 'acl' in text and 'katalog' in text


def test_funkcja_ostrzega_o_niezachowaniu_trybu():
 text=(zapisz_json_atomowo.__doc__ or '').lower()
 assert 'umask' in text and 'nie zachowuje' in text
