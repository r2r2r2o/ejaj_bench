"""test_1580_rpc_logging_records_formatted_messages_and_resets — wyodrębnione z tests/test_shard08_rpc_logging_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.sandbox import run_python_sandboxed

def run(source, test):
 return run_python_sandboxed(source,test,{},timeout_s=20)


def test_rpc_logging_records_formatted_messages_and_resets():
 source='''import logging
log=logging.getLogger('app.child')
def emit(path):
 log.error('problem: %s',path)
'''
 test='''
_rpc_logging_start()
emit('a-ścieżka')
events=_rpc_logging_read()
assert events==[(40,'problem: a-ścieżka')]
_rpc_logging_start()
assert _rpc_logging_read()==[]
emit('b')
assert _rpc_logging_read()==[(40,'problem: b')]
'''
 result=run(source,test)
 assert result['passed'],result

