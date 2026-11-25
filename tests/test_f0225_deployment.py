import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

cases=json.loads((Path(__file__).parent/'f0225_original_answers.json').read_text())

def test_original_cases_and_reference():
 t=get_task('k8s-deployment-yaml')
 assert _evaluate(t,cases['wrong-image-replicas-swapped-probes'])[0]==0
 assert _evaluate(t,cases['reference-under-review'])[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]==0

def test_correct_unfenced_and_different_labels():
 t=get_task('k8s-deployment-yaml')
 alternate=t.solution.replace('```yaml\n','').replace('\n```','').replace('{app: app}', '{component: api}').replace('port: 8080','port: http')
 assert _evaluate(t,alternate)[0]==1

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

def test_swapped_explanations():
 t=get_task('k8s-deployment-yaml'); yaml=t.solution.split('```')[1]
 answer='```'+yaml+'```\nreadinessProbe powoduje restart kontenera, a livenessProbe jedynie odcina ruch z Service.'
 assert _evaluate(t,answer)[0]==0

def test_duplicate_key_rejected():
 t=get_task('k8s-deployment-yaml')
 assert _evaluate(t,t.solution.replace('replicas: 3','replicas: 1\n  replicas: 3'))[0]==0

@pytest.mark.parametrize('desc',[
 'readiness: nie odcina ruchu. liveness: powoduje restart kontenera.',
 'readiness: odcina ruch w Service. liveness: nie powoduje restartu kontenera.',
])
def test_negated_probe_effects(desc):
 t=get_task('k8s-deployment-yaml');manifest=t.solution.split('```')[1]
 assert _evaluate(t,'```'+manifest+'```\n'+desc)[0]==0
