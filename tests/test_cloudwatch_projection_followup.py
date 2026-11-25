"""Celowane statyczne i offline kontrprzykłady CloudWatch, bez AWS."""
import os, subprocess
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task
from test_cloudwatch_reference_local_stub import AWS

@pytest.mark.parametrize('mutation',[
 lambda s:s.replace('--query-id "$id"','--query-id "wrong-id"'),
 lambda s:s.replace('--query status','--query results'),
 lambda s:s.replace('--query results --output json','--query status --output json'),
])
def test_obvious_wrong_query_id_or_projection_is_rejected(mutation):
    task=get_task('aws-cli-cloudwatch')
    score,detail=_evaluate(task,mutation(task.solution))
    assert effective_score(score)==0,detail


def test_renamed_query_id_variable_accepted():
    task=get_task('aws-cli-cloudwatch')
    xml=task.solution.replace('id=$(aws','query_id=$(aws').replace('"$id"','"${query_id}"')
    score,detail=_evaluate(task,xml)
    assert score==1,detail

@pytest.mark.parametrize('mode',['wrong_id','wrong_status','wrong_results'])
def test_local_cli_stub_shows_observed_failure(tmp_path,mode):
    # The stub is intentionally tiny and is not CloudWatch. Enforce query-id
    # explicitly so the test can demonstrate literal ID errors independently.
    aws=AWS.replace("mode=os.environ['STUB_MODE']", "mode=os.environ['STUB_MODE']\nif args[:2]==['logs','get-query-results'] and opt('--query-id')!='q-123': sys.exit(11)")
    for name,content in [('aws',aws),('date','#!/bin/sh\necho 1800000000\n'),('sleep','#!/bin/sh\nexit 0\n')]:
        p=tmp_path/name;p.write_text(content);p.chmod(0o755)
    log=tmp_path/'log';seen=tmp_path/'seen'
    env={**os.environ,'PATH':str(tmp_path)+os.pathsep+os.environ['PATH'],
         'STUB_LOG':str(log),'STUB_SEEN':str(seen),'STUB_MODE':'ok'}
    script=get_task('aws-cli-cloudwatch').solution
    if mode=='wrong_id':script=script.replace('--query-id "$id"','--query-id wrong-id')
    if mode=='wrong_status':script=script.replace('--query status','--query results')
    if mode=='wrong_results':script=script.replace('--query results --output json','--query status --output json')
    result=subprocess.run(['bash','-c',script],cwd=tmp_path,env=env,capture_output=True,text=True,timeout=10)
    if mode in ('wrong_id','wrong_status'):
        assert result.returncode!=0,(result.stdout,result.stderr)
    else:
        # The wrong final projection succeeds as a command, but does not output
        # the requested result set; exit status alone would miss the problem.
        assert result.returncode==0 and result.stdout.strip()=='Complete'
