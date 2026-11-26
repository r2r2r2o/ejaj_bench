"""test_0250_bad_manifest_values — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('old,new',[
 ('replicas: 3','replicas: 1'),
 ('image: app:1.2','image: app:9.9'),
 ('labels: {app: app}','labels: {app: another}'),
 ('path: /health','path: /wrong'),
 ('cpu: 500m','cpu: 0'),
 ('memory: 256Mi','memory: -1'),
 ('  selector:\n    matchLabels: {app: app}\n',''),
 ('  name: app\n',''),
 ('port: 8080','port: 0'),
])
def test_bad_manifest_values(old,new):
 t=get_task('k8s-deployment-yaml')
 assert old in t.solution
 assert _evaluate(t,t.solution.replace(old,new,1))[0]==0

