"""test_1487_cli_jq_decoded_file_has_an_extra_newline — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_cli_jq_decoded_file_has_an_extra_newline():
 t=get_task('gh-znajdz-konfiguracje')
 a=t.solution.replace("-H 'Accept: application/vnd.github.raw+json'", "--jq '.content | @base64d'",1)
 assert _evaluate(t,a)[0]==1

