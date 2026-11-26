"""test_0503_desktop_wrong_meanings — wyodrębnione z tests/test_audit_wpf_datacontext.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_desktop_wrong_meanings():
 dc=get_task('wpf-datacontext')
 assert _evaluate(dc,answers[dc.key].replace('WPF dziedziczy','WPF nie dziedziczy'))[0]<2/3
 dlg=get_task('winforms-modalny')
 assert _evaluate(dlg,'Show() otwiera modalnie. ShowDialog() jest niemodalny i nie blokuje.')[0]<2/3

