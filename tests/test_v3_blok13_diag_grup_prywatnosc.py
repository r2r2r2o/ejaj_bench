"""B149: dokumentacja ostrzega o wrażliwej diagnostyce, bez zmiany wyniku."""
from pathlib import Path
from localbench.v3.reporter import GroupResolver


def test_readme_nazywa_pola_z_surowymi_danymi():
 text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf-8')
 assert 'klucze_bez_zadania' in text and 'przyklady_roznych_poziomow' in text
 assert 'bledy_lookupu_grup' in text and 'dane wrażliwe' in text


def test_resolver_ostrzega_o_surowych_wyjatkach():
 doc=GroupResolver.__doc__ or ''
 assert 'klucze' in doc.lower() and 'wyjątk' in doc.lower() and 'wrażliw' in doc.lower()
