"""test_1513_old_reference_fails_empty_input — wyodrębnione z tests/test_shard08_hosts_dynamic_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_old_reference_fails_empty_input():
 t=get_task('bash-przetwarzanie')
 bad='''set -euo pipefail
grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort | uniq -c | sort -rn | awk '{print $2, $1}'
echo "UNIKALNE: $(grep -o 'host=[^ ]*' logs/app.log | cut -d= -f2 | sort -u | wc -l)"'''
 assert _evaluate(t,bad)[0]<1

