"""test_1464_broker_reference_reads_contents_and_parses_toml — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.ext import _extract_script
from localbench.tasks import get_task
from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_broker_reference_reads_contents_and_parses_toml():
 script=_extract_script(get_task('gh-znajdz-konfiguracje').solution)
 ok,out,note,detail=run_candidate(script,TOML)
 assert ok,(out,note,detail)
 assert out in (TOML+'>=3.73\n',TOML+'\n>=3.73\n')
 assert note==2

