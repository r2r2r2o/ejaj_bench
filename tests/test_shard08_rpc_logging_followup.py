"""Obserwacja logging jest kontrolowaną sondą, nie granicą antyadwersarialną."""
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


def test_rpc_capture_read_before_start_fails_closed():
 result=run('def emit(): pass', '_rpc_logging_read()')
 assert not result['passed'],result
