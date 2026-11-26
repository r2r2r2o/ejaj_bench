"""test_1299_s3_reference_vs_known_wrong_mutations_on_local_endpoint — wyodrębnione z tests/test_shard07_aws_local_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import http.server
import os
import pytest
import subprocess
import threading
from pathlib import Path

CLI=Path('/tmp/awscheck/bin/aws')


pytestmark=pytest.mark.skipif(not CLI.is_file(),reason='brak lokalnej instalacji AWS CLI v1 do testów offline')


def test_s3_reference_vs_known_wrong_mutations_on_local_endpoint(tmp_path):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            contents=''.join(f'<Contents><Key>{key}</Key><LastModified>{stamp}</LastModified><Size>1</Size></Contents>' for key,stamp in [
                ('2026/older','2026-10-10T23:59:59.000Z'),
                ('2026/equal','2026-10-11T00:00:00.000Z'),
                ('2026/millisecond','2026-10-11T00:00:00.500Z'),
                ('2026/next-millisecond','2026-10-11T00:00:00.501Z'),
                ('2026/newer','2026-10-11T00:00:01.000Z')])
            xml=('<?xml version="1.0" encoding="UTF-8"?><ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">'
                 '<Name>acme-logs</Name><Prefix>2026/</Prefix><IsTruncated>false</IsTruncated>'+contents+'</ListBucketResult>')
            self.send_response(200);self.send_header('Content-Type','application/xml');self.end_headers();self.wfile.write(xml.encode())
        def log_message(self,*args): pass
    server=http.server.HTTPServer(('127.0.0.1',0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        date=tmp_path/'date'
        date.write_text('''#!/bin/sh
case "$*" in
  *+%s%N*) echo "$FAKE_NOW_NS";;
  *) exec /bin/date "$@";;
esac
''')
        date.chmod(0o755)
        env={**os.environ,'PATH':str(tmp_path)+':/tmp/awscheck/bin:'+os.environ['PATH'],'PYTHONPATH':'/tmp/awscheck',
             'AWS_ACCESS_KEY_ID':'fixture','AWS_SECRET_ACCESS_KEY':'fixture','AWS_DEFAULT_REGION':'us-east-1',
             'AWS_EC2_METADATA_DISABLED':'true','AWS_CONFIG_FILE':str(tmp_path/'none'),
             'AWS_SHARED_CREDENTIALS_FILE':str(tmp_path/'none'),'NO_PROXY':'127.0.0.1',
             'FAKE_NOW_NS':'1794268800000000000'}
        reference=get_task('aws-cli-s3').solution
        cases={
            'correct':reference,
            'inclusive':reference.replace('LastModified<','LastModified<='),
            'wrong_field':reference.replace('].Key','].LastModified'),
            'wrong_age':reference.replace('30 * 24 * 60 * 60','31 * 24 * 60 * 60'),
        }
        outputs={}
        for name,script in cases.items():
            script=script.replace('aws s3api',f'aws --endpoint-url http://127.0.0.1:{server.server_port} s3api')
            p=subprocess.run(['bash','-c',script],cwd=tmp_path,env=env,capture_output=True,text=True,timeout=20)
            assert p.returncode==0,(name,p.stderr)
            outputs[name]=(tmp_path/'stare.txt').read_text()
        assert outputs['correct'].split()==['2026/older']
        assert outputs['inclusive'].split()==['2026/older','2026/equal']
        assert outputs['wrong_field'].strip()=='2026-10-10T23:59:59.000Z'
        assert outputs['wrong_age'].strip()==''
        # Ścisła granica przy podmilisekundowym czasie bieżącym: obiekt
        # 0.500 jest starszy od progu 0.500000001, ale nie od 0.500000000.
        for now,expected in [
            ('1794268800500000000',['2026/older','2026/equal']),
            ('1794268800500000001',['2026/older','2026/equal','2026/millisecond']),
        ]:
            script=reference.replace('aws s3api',f'aws --endpoint-url http://127.0.0.1:{server.server_port} s3api')
            p=subprocess.run(['bash','-c',script],cwd=tmp_path,env={**env,'FAKE_NOW_NS':now},capture_output=True,text=True,timeout=20)
            assert p.returncode==0,p.stderr
            assert (tmp_path/'stare.txt').read_text().split()==expected
    finally:
        server.shutdown()

