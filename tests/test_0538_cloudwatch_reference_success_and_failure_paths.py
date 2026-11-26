"""test_0538_cloudwatch_reference_success_and_failure_paths — wyodrębnione z tests/test_cloudwatch_reference_local_stub.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
from localbench.tasks import get_task
import json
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


@pytest.mark.parametrize(('mode','expected'),[
    ('ok',0),('start_error',1),('poll_error',1),('failed_status',1),('result_error',7),
])
def test_cloudwatch_reference_success_and_failure_paths(tmp_path,mode,expected):
    for name,content in [('aws',AWS),('date','#!/bin/sh\nprintf "1800000000\\n"\n'),
                         ('sleep','#!/bin/sh\nexit 0\n')]:
        p=tmp_path/name; p.write_text(content); p.chmod(0o755)
    log=tmp_path/'log'; seen=tmp_path/'seen'
    env={**os.environ,'PATH':str(tmp_path)+os.pathsep+os.environ['PATH'],
         'STUB_LOG':str(log),'STUB_SEEN':str(seen),'STUB_MODE':mode}
    p=subprocess.run(['bash','-c',get_task('aws-cli-cloudwatch').solution],env=env,
                     cwd=tmp_path,text=True,capture_output=True,timeout=10)
    assert p.returncode==expected,(p.stdout,p.stderr)
    calls=[json.loads(line) for line in log.read_text().splitlines()]
    first=calls[0]
    def opt(args,name): return args[args.index(name)+1]
    assert first[:2]==['logs','start-query']
    assert opt(first,'--log-group-name')=='/aws/lambda/api'
    assert opt(first,'--start-time')=='1799999100'
    assert opt(first,'--end-time')=='1800000000'
    assert opt(first,'--query-string')=='filter level="ERROR" | stats count(*) by endpoint'
    assert opt(first,'--query')=='queryId' and opt(first,'--output')=='text'
    if mode=='ok':
        assert len(calls)==4
        assert all(opt(call,'--query-id')=='q-123' for call in calls[1:])
        assert opt(calls[-1],'--query')=='results' and opt(calls[-1],'--output')=='json'
        assert json.loads(p.stdout)==[{'endpoint':'/foo','count':3}]
    if mode in {'start_error','poll_error','failed_status'}:
        assert all('--query' not in call or opt(call,'--query')!='results' for call in calls[1:])

