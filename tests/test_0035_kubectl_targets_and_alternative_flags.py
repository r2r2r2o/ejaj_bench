"""test_0035_kubectl_targets_and_alternative_flags — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

bad=json.loads((Path(__file__).parent/'f0214_original_answers.json').read_text())


def test_kubectl_targets_and_alternative_flags():
 t=get_task('tool-kubectl')
 assert _evaluate(t,bad['tool-kubectl'])[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]==0
 alternative='1) kubectl --namespace=prod get po\n2) kubectl -nprod logs api-1\n3) kubectl exec --stdin api-1 -- bash'
 assert _evaluate(t,alternative)[0]==1
 assert _evaluate(t,alternative.replace('logs api-1','logs other'))[0]==0
 assert _evaluate(t,alternative.replace('exec --stdin api-1','exec --stdin -n dev api-1'))[0]==0
 assert _evaluate(t,alternative.replace(' -nprod logs',' -ndev logs'))[0]==0

