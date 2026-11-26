"""test_1581_rpc_capture_read_before_start_fails_closed — wyodrębnione z tests/test_shard08_rpc_logging_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.sandbox import run_python_sandboxed

def run(source, test):
 return run_python_sandboxed(source,test,{},timeout_s=20)


def test_rpc_capture_read_before_start_fails_closed():
 result=run('def emit(): pass', '_rpc_logging_read()')
 assert not result['passed'],result

