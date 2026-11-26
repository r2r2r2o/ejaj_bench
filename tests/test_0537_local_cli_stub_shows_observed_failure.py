"""test_0537_local_cli_stub_shows_observed_failure — wyodrębnione z tests/test_cloudwatch_projection_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import sys
from localbench.tasks import get_task
import os
import pytest
import subprocess

AWS = r'''#!/usr/bin/env python3
import json,os,sys
args=sys.argv[1:]
log=os.environ['STUB_LOG']
with open(log,'a') as out: out.write(json.dumps(args)+'\n')
def opt(flag):
 try: return args[args.index(flag)+1]
 except (ValueError,IndexError): return None
mode=os.environ['STUB_MODE']
if args[:2]==['logs','start-query']:
 if mode=='start_error': sys.exit(9)
 print('q-123')
elif args[:2]==['logs','get-query-results'] and opt('--query')=='status':
 if mode=='poll_error': sys.exit(8)
 if mode=='failed_status': print('Failed')
 elif not os.path.exists(os.environ['STUB_SEEN']):
  open(os.environ['STUB_SEEN'],'w').close(); print('Running')
 else: print('Complete')
elif args[:2]==['logs','get-query-results'] and opt('--query')=='results':
 if mode=='result_error': sys.exit(7)
 print('[{"endpoint":"/foo","count":3}]')
else: sys.exit(6)
'''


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

