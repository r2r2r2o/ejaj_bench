"""test_1282_trusted_aws_reference_shell_arguments_offline — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import sys
import os
import time
from localbench.tasks import get_task
import subprocess

def test_trusted_aws_reference_shell_arguments_offline(tmp_path):
    import json, os, time
    fake=tmp_path/'aws'
    fake.write_text('''#!/usr/bin/env python3
import sys, json, os
with open(os.environ['FAKE_LOG'], 'a') as f: f.write(json.dumps(sys.argv[1:])+'\\n')
a=sys.argv[1:]
if a[:2]==['logs','start-query']: print('id-123')
elif a[:2]==['logs','get-query-results']:
 print('Complete' if a[a.index('--query')+1]=='status' else '[]')
else: print('key1')
''')
    fake.chmod(0o755)
    env={**os.environ, 'PATH':str(tmp_path)+os.pathsep+os.environ['PATH'], 'FAKE_LOG':str(tmp_path/'calls.jsonl')}
    now=time.time()
    for key in ('aws-cli-s3','aws-cli-cloudwatch'):
        p=subprocess.run(['bash','-c',get_task(key).solution], cwd=tmp_path, env=env, capture_output=True,text=True,timeout=10)
        assert p.returncode==0,p.stderr
    calls=[json.loads(x) for x in (tmp_path/'calls.jsonl').read_text().splitlines()]
    s3=calls[0]; query=s3[s3.index('--query')+1]
    assert query.startswith('not_null(Contents, `[]`)[?LastModified<`"') and query.endswith('"`].Key')
    assert (tmp_path/'stare.txt').read_text()=='key1\n'
    cloud=calls[1]; start=int(cloud[cloud.index('--start-time')+1]); end=int(cloud[cloud.index('--end-time')+1])
    assert end-start==900 and abs(end-now)<10
    assert calls[2][:2]==['logs','get-query-results'] and calls[3][:2]==['logs','get-query-results']
    assert calls[3][calls[3].index('--query')+1]=='results'

