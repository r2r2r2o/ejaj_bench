"""test_0534_reference_via_aws_cli_v1_against_loopback — wyodrębnione z tests/test_cloudwatch_aws_cli_local_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import http.server
import json
import os
import pytest
import subprocess
import threading
from pathlib import Path

CLI=Path('/tmp/awscheck/bin/aws')


pytestmark=pytest.mark.skipif(not CLI.is_file(),reason='brak lokalnego AWS CLI v1')


@pytest.mark.parametrize(('mode','expected_exit'),[
    ('ok',0), ('failed_status',1), ('start_error',1), ('poll_error',1), ('result_error','nonzero'),
])
def test_reference_via_aws_cli_v1_against_loopback(tmp_path,mode,expected_exit):
    calls=[]
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            target=self.headers.get('X-Amz-Target','').split('.')[-1]
            args=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            calls.append((target,args))
            if target=='StartQuery':
                error=mode=='start_error'; response={'queryId':'12345678-1234-1234-1234-123456789012'}
            elif target=='GetQueryResults':
                n=sum(1 for name,_ in calls if name=='GetQueryResults')
                error=(mode=='poll_error' or mode=='result_error' and n==3)
                status=('Failed' if mode=='failed_status' else 'Running' if n==1 else 'Complete')
                response={'status':status,'results':[[{'field':'endpoint','value':'/foo'},{'field':'n','value':'3'}]]}
            else:
                error=True;response={}
            if error: response={'__type':'ServiceUnavailableException','message':'stub error'}
            payload=json.dumps(response).encode()
            self.send_response(500 if error else 200)
            self.send_header('Content-Type','application/x-amz-json-1.1')
            self.send_header('Content-Length',str(len(payload)))
            self.end_headers();self.wfile.write(payload)
        def log_message(self,*args): pass
    server=http.server.HTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        for name,content in [('date','#!/bin/sh\necho 1800000000\n'),('sleep','#!/bin/sh\nexit 0\n')]:
            path=tmp_path/name;path.write_text(content);path.chmod(0o755)
        env={**os.environ,'PATH':str(tmp_path)+':/tmp/awscheck/bin:'+os.environ['PATH'],
            'PYTHONPATH':'/tmp/awscheck','AWS_ACCESS_KEY_ID':'fixture','AWS_SECRET_ACCESS_KEY':'fixture',
            'AWS_DEFAULT_REGION':'us-east-1','AWS_EC2_METADATA_DISABLED':'true','AWS_MAX_ATTEMPTS':'1',
            'AWS_CONFIG_FILE':str(tmp_path/'absent'),'AWS_SHARED_CREDENTIALS_FILE':str(tmp_path/'absent'),
            'NO_PROXY':'127.0.0.1'}
        script=get_task('aws-cli-cloudwatch').solution.replace('aws logs ',f'aws --endpoint-url http://127.0.0.1:{server.server_port} logs ')
        result=subprocess.run(['bash','-c',script],cwd=tmp_path,env=env,text=True,capture_output=True,timeout=30)
        # The final fetch propagates the CLI's own status (255 in this v1),
        # rather than converting every service failure to exactly exit 1.
        assert (result.returncode != 0 if expected_exit=='nonzero' else result.returncode==expected_exit), (result.returncode,result.stdout,result.stderr,calls)
        assert calls[0][0]=='StartQuery'
        first=calls[0][1]
        assert first['logGroupName']=='/aws/lambda/api'
        assert first['startTime']==1799999100 and first['endTime']==1800000000
        assert first['queryString']=='filter level="ERROR" | stats count(*) by endpoint'
        if mode=='ok':
            assert len(calls)==4
            assert all(args['queryId']=='12345678-1234-1234-1234-123456789012' for _,args in calls[1:])
            assert json.loads(result.stdout)==[[{'field':'endpoint','value':'/foo'},{'field':'n','value':'3'}]]
    finally:
        server.shutdown()

