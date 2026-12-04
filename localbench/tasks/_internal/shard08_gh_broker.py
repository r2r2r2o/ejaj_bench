"""Eksperymentalny, offline broker odpowiedzi Contents API dla workera Bash.

Fixture znajduje się w zaufanym rodzicu, a nie w katalogu kandydata. Worker
jest uruchamiany przez ten sam launcher izolowany; dostępne są jedynie zwykłe
stdin/stdout workera, bez dodatkowych pass_fds i bez socketów. Proces kandydata
widzi kanał brokera: może go użyć bezpośrednio, sfałszować żądanie lub zmienić
stub. To NIE jest dowód wykonania gh ani granica integralności przeciw celowo
wrogim skryptom. Zdarzenia protokołu i output są danymi niezaufanymi.
"""
from __future__ import annotations

import base64
import json
import os
import select
import stat
import subprocess
import tempfile
import time
from pathlib import Path

from localbench.infra import GradingInfrastructure
from localbench.isolated_worker import WorkerUnavailable, terminate
from localbench.sandbox import (_clean_env, _limits_kwargs, require_host_isolation,
                       worker_spawn, DEFAULT_MEMORY_MB)

# To kod stuba, nie sekret. Cała odpowiedź API powstaje w RODZICU.
# Lock serializuje współbieżne wywołania gh: każdy stub otwiera lockfile
# niezależnie (osobny opis pliku), bo fd 3/4 są współdzielone przez fork
# i ich blokowanie by nie działało. Kandydat omijający stub nie ma tej
# gwarancji; usunięcie lockfile szkodzi tylko jemu samemu.
STUB = r'''import fcntl,json,os,sys,tempfile
req=json.dumps({'args':sys.argv[1:]},ensure_ascii=False,separators=(',',':')).encode()+b'\n'
if len(req)>8192: sys.exit(4)
try: lock=os.open('.gh-broker.lock',os.O_CREAT|os.O_RDWR,0o600)
except OSError: sys.exit(5)
try:
 fcntl.flock(lock,fcntl.LOCK_EX)
 try:
  while req:
   n=os.write(4,req)
   if n<=0: sys.exit(5)
   req=req[n:]
  line=bytearray()
  while len(line)<=65536:
   c=os.read(3,1)
   if not c: sys.exit(5)
   if c==b'\n': break
   line+=c
  else: sys.exit(5)
  try: response=json.loads(line)
  except Exception: sys.exit(5)
 finally: fcntl.flock(lock,fcntl.LOCK_UN)
except OSError: sys.exit(5)
finally: os.close(lock)
if not response.get('ok'): sys.exit(6)
data=response['body']
args=sys.argv[1:]
expr=None
for i,a in enumerate(args):
 if a in ('--jq','-q') and i+1<len(args): expr=args[i+1]
 if a.startswith('--jq='): expr=a.split('=',1)[1]
if expr is not None:
 # Feed jq from private temporary storage and replace the shim, not fork it.
 with tempfile.TemporaryFile(dir='/tmp') as source:
  source.write(data.encode('utf-8'))
  source.seek(0)
  if source.fileno()==0: os.set_inheritable(0,True)
  else: os.dup2(source.fileno(),0)
  os.close(3);os.close(4)
  os.execvp('jq',['jq','-r',expr])
sys.stdout.write(data)
'''


def _response(req: object, toml: str) -> dict:
    if not isinstance(req,dict) or set(req)!={'args'}:return {'ok':False}
    args=req['args']
    if not isinstance(args,list) or len(args)>100 or any(not isinstance(x,str) or len(x)>4096 for x in args):
        return {'ok':False}
    if not args or args[0]!='api':return {'ok':False}
    args=args[1:]
    paths=[a for a in args if a.split('?',1)[0].strip('/')=='repos/pallets/flask/contents/pyproject.toml']
    if len(paths)!=1:return {'ok':False}
    method=None; has_field=False; raw=False
    for i,a in enumerate(args):
        if a in ('-X','--method'):
            # Brak wartości po fladze to błąd wywołania, nie domyślny GET.
            if i+1>=len(args):return {'ok':False}
            method=args[i+1].upper()
        elif a.startswith('--method='):method=a.split('=',1)[1].upper()
        elif a.startswith('-X') and len(a)>2:method=a[2:].upper()
        elif a in ('-f','--raw-field','-F','--field') or a.startswith(('--raw-field=','--field=')) or (a.startswith(('-f','-F')) and len(a)>2):has_field=True
        elif a in ('-H','--header'):
            if i+1<len(args) and 'application/vnd.github.raw' in args[i+1].lower():raw=True
        elif a.startswith('--header='):
            if 'application/vnd.github.raw' in a.split('=',1)[1].lower():raw=True
        elif a.startswith('-H') and len(a)>2:
            if 'application/vnd.github.raw' in a[2:].lower():raw=True
    effective=method if method is not None else ('POST' if has_field else 'GET')
    if effective!='GET':return {'ok':False}
    if raw:body=toml
    else:body=json.dumps({'name':'pyproject.toml','encoding':'base64','content':base64.b64encode(toml.encode()).decode()})+'\n'
    return {'ok':True,'body':body}


def _read_regular(path: Path, max_bytes: int = 200000) -> bytes:
    """Nie podążaj za symlinkiem ani nie blokuj się na FIFO kandydata."""
    fd=os.open(path,os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info=os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size>max_bytes:raise ValueError('niedozwolony plik wyjściowy')
        data=bytearray()
        while len(data)<=max_bytes:
            part=os.read(fd,min(65536,max_bytes+1-len(data)))
            if not part:break
            data.extend(part)
        if len(data)>max_bytes:raise ValueError('nadmiarowe wyjście')
        return bytes(data)
    finally:os.close(fd)


def run_candidate(script: str, toml: str, *, timeout_s: float=30.) -> tuple[bool,str,int,str]:
    """(exit_ok, stdout, liczba poprawnych żądań, opis). Fail-closed.

    Dane wejściowe brokera mogą być wrogie; zewnętrzny werdykt należy policzyć
    tylko w rodzicu. Współbieżne wywołania STUBA są serializowane lockiem
    flock, więc każde dostaje własną odpowiedź; protokół nie ma
    multipleksacji i kod omijający stub nie ma gwarancji parowania.
    """
    refusal=require_host_isolation()
    if refusal:raise GradingInfrastructure(refusal.get('output','brak izolacji'))
    with tempfile.TemporaryDirectory(prefix='lb-gh-broker-') as tmp:
        root=Path(tmp)
        (root/'candidate.sh').write_text(script,encoding='utf-8')
        (root/'gh_stub.py').write_text(STUB,encoding='utf-8')
        # fd 3/4 to te same kanały stdin/stdout uruchomionego workera; nie są
        # nowymi deskryptorami hosta dodanymi przez pass_fds.
        # Funkcja działa także po zmianie PATH lub na noexec. Zewnętrzna
        # powłoka nie musi żyć przez cały czas działania skryptu.
        harness=('exec 3<&0 4>&1; '
                 'export LOCALBENCH_GH_STUB="$PWD/gh_stub.py"; '
                 'gh() { python3 "$LOCALBENCH_GH_STUB" "$@"; }; export -f gh; '
                 'exec bash --noprofile --norc candidate.sh > candidate.out')
        try:
            # The worker may start the candidate just before sending readiness.
            # Do not let its stderr enter a startup error or hold up the broker.
            proc=worker_spawn(['bash','--noprofile','--norc','-c',harness],cwd=tmp,
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
                              env=_clean_env(),**_limits_kwargs(DEFAULT_MEMORY_MB))
        except (WorkerUnavailable,OSError) as exc:raise GradingInfrastructure(str(exc)) from exc
        stdin,stdout=proc.stdin,proc.stdout
        assert stdin is not None and stdout is not None
        deadline=time.monotonic()+timeout_s
        buffer=bytearray();good=0;total=0;reason='ok'; rc=None
        try:
            while True:
                left=deadline-time.monotonic()
                if left<=0:reason='timeout';break
                ready,_,_=select.select([stdout],[],[],left)
                if not ready:reason='timeout';break
                chunk=os.read(stdout.fileno(),4096)
                if not chunk:break
                buffer.extend(chunk)
                if len(buffer)>16384:reason='zbyt duży protokół';break
                while b'\n' in buffer:
                    line,_,rest=buffer.partition(b'\n');buffer=bytearray(rest)
                    total+=1
                    if total>40 or len(line)>8192:reason='limit żądań';break
                    try:reply=_response(json.loads(line),toml)
                    except (ValueError,TypeError,UnicodeError,RecursionError):reply={'ok':False}
                    if reply.get('ok'):good+=1
                    try:stdin.write(json.dumps(reply,ensure_ascii=False).encode()+b'\n');stdin.flush()
                    except (BrokenPipeError,OSError,ValueError):reason='kanał zamknięty';break
                if reason!='ok':break
            if buffer and reason=='ok':reason='niepełny protokół'
            if reason=='ok':
                try:rc=proc.wait(timeout=max(.01,deadline-time.monotonic()))
                except subprocess.TimeoutExpired:reason='timeout'
        finally:
            # Także po wyjściu lidera: potomkowie nie mogą zmienić pliku podczas
            # odczytu w zaufanym rodzicu.
            terminate(proc)
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:pass
            for stream in (stdin,stdout):
                try:stream.close()
                except OSError:pass
        if reason!='ok' or rc!=0:return False,'',good,reason if reason!='ok' else f'kod {rc}'
        try:out=_read_regular(root/'candidate.out').decode('utf-8')
        except (OSError,ValueError,UnicodeError):return False,'',good,'niedostępne wyjście'
        return True,out,good,'ok'
