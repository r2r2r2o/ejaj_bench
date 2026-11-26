"""test_0248_original_cases_and_reference — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from pathlib import Path
import json

cases=json.loads((Path(__file__).parent/'f0225_original_answers.json').read_text())


def test_original_cases_and_reference():
 t=get_task('k8s-deployment-yaml')
 assert _evaluate(t,cases['wrong-image-replicas-swapped-probes'])[0]==0
 assert _evaluate(t,cases['reference-under-review'])[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]==0

