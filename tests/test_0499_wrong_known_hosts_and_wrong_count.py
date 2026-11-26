"""test_0499_wrong_known_hosts_and_wrong_count — wyodrębnione z tests/test_audit_ssh_keys.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

answers=json.loads((Path(__file__).parent/'f0203_original_answers.json').read_text())


def test_wrong_known_hosts_and_wrong_count():
 t=get_task('tool-ssh-klucze')
 assert _evaluate(t,'Klucz 600 jest dostępny tylko dla właściciela. known_hosts przechowuje prywatny klucz publiczny serwera.')[0]<2/3
 assert _evaluate(t,answers[t.key]+' Dodatkowe zdanie.')[0]<2/3

