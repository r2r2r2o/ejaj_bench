"""Sama analiza tekstu; polecenia curl i tar nie są wykonywane."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

bad=json.loads((Path(__file__).parent/'f0214_original_answers.json').read_text())
good=json.loads((Path(__file__).parent/'f0215_original_answers.json').read_text())

@pytest.mark.parametrize('key',['tool-tar-archiwum','tool-curl-json','tool-docker-podstawy'])
def test_original_bad_and_reference(key):
 t=get_task(key)
 assert _evaluate(t,bad[key])[0]<2/3
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

@pytest.mark.parametrize('case',good,ids=lambda c:c['label'])
def test_original_alternatives(case):
 assert _evaluate(get_task(case['key']),case['answer'])[0]==1

@pytest.mark.parametrize('answer',[
 "curl --json '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl -XPOST -H 'Content-Type: application/json' -d '{\"name\":\"Ala\"}' https://api.example.com/users",
])
def test_curl_valid_variations(answer):
 assert _evaluate(get_task('tool-curl-json'),answer)[0]==1

@pytest.mark.parametrize('answer',[
 "curl --json '{\"name\":\"Bob\"}' https://api.example.com/users",
 "curl --json '{\"name\":\"Ala\"}' https://other.example/users",
 "curl -X GET --json '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl -d '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl --json '{\"name\":\"Ala\"}' -H 'Content-Type: text/plain' https://api.example.com/users",
])
def test_curl_rejects_wrong_parts(answer):
 assert _evaluate(get_task('tool-curl-json'),answer)[0]==0

@pytest.mark.parametrize('answer',[
 'tar -czf logs.tar.gz other\ntar -xzf logs.tar.gz',
 'tar -czf logs.tar.gz logs\ntar -xzf other.tar.gz',
 'tar -cf logs.tar.gz logs\ntar -xf logs.tar.gz',
])
def test_tar_rejects_wrong_parts(answer):
 assert _evaluate(get_task('tool-tar-archiwum'),answer)[0]==0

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
