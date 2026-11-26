"""test_1322_sigterm_handler_and_sigkill_independent_posix_process — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
import os
import time
import subprocess
import pytest

def test_sigterm_handler_and_sigkill_independent_posix_process():
    import os, signal, subprocess, sys
    if os.name != 'posix':
        pytest.skip('świadek sygnałów wymaga POSIX')
    program='''import signal,sys,time
def handle(sig,frame):
    print("HANDLED", flush=True)
    sys.exit(0)
signal.signal(signal.SIGTERM,handle)
print("READY",flush=True)
while True: time.sleep(1)
'''
    for sig, expected_code, expected_text in ((signal.SIGTERM,0,'HANDLED'),(signal.SIGKILL,-signal.SIGKILL,'')):
        proc=subprocess.Popen([sys.executable,'-u','-c',program],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        try:
            assert proc.stdout.readline().strip()=='READY'
            proc.send_signal(sig)
            out,err=proc.communicate(timeout=5)
            assert proc.returncode==expected_code,(proc.returncode,err)
            assert out.strip()==expected_text
        finally:
            if proc.poll() is None:
                proc.kill();proc.wait(timeout=5)

