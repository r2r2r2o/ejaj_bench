"""test_1418_old_line_count_and_ls_word_splitting_fails — wyodrębnione z tests/test_shard08_bash_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_old_line_count_and_ls_word_splitting_fails():
 task=get_task('bash-logi-bledow')
 script='''set -euo pipefail
total=0
for file in $(ls logs/*.log | sort); do
 count=$(grep -c ERROR "$file" || true)
 echo "$(basename "$file"): $count"
 total=$((total + count))
done
echo "TOTAL: $total"
'''
 assert _evaluate(task,script)[0]<1

