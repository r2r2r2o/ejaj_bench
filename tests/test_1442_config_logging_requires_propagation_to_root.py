"""test_1442_config_logging_requires_propagation_to_root — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_config_logging_requires_propagation_to_root():
 # Jawny kontrakt: capture jest na root; odcięta propagacja nie przechodzi.
 t=get_task('clean-bledy')
 old='log = logging.getLogger(__name__)'
 code=t.solution.replace(old,old+'; log.propagate=False')
 assert code!=t.solution
 assert _evaluate(t,code)[0]<1

