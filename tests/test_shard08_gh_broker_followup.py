"""Offline broker i jego ograniczona granica: to nie prawdziwy GitHub."""
import json
import pytest
from localbench.tasks import get_task
from localbench.tasks.shells import _extract_script
from localbench.tasks._shard08_gh_broker import _response,run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'
ENDPOINT='repos/pallets/flask/contents/pyproject.toml'


def test_broker_reference_reads_contents_and_parses_toml():
 script=_extract_script(get_task('gh-znajdz-konfiguracje').solution)
 ok,out,note,detail=run_candidate(script,TOML)
 assert ok,(out,note,detail)
 assert out in (TOML+'>=3.73\n',TOML+'\n>=3.73\n')
 assert note==2


def test_broker_old_fixture_bypass_no_longer_reads_fixture():
 script='''gh api repos/pallets/flask/contents/pyproject.toml >/dev/null
f=fixture; f+=.toml
cat "$f"
python3 -c 'import tomllib,sys;print(tomllib.load(open(sys.argv[1],"rb"))["project"]["requires-python"])' "$f"
'''
 ok,out,note,detail=run_candidate(script,TOML)
 assert not ok and out=='' and note==1


def test_broker_candidate_cannot_discover_fixture_at_start():
 ok,out,note,detail=run_candidate('find . -type f -maxdepth 2 -print | sort',TOML)
 assert ok,(out,note,detail)
 assert 'fixture.toml' not in out
 assert 'broker-secret-example' not in out
 assert note==0


@pytest.mark.parametrize('args,ok',[
 (['api',ENDPOINT],True),
 (['api',ENDPOINT,'-f','ref=main'],False),
 (['api',ENDPOINT,'-X','GET','-f','ref=main'],True),
 (['api',ENDPOINT,'-X','get','-f','ref=main'],True),
 (['api',ENDPOINT,'-XGET'],True),
 (['api',ENDPOINT,'-XPOST'],False),
 (['api',ENDPOINT,'--method=GET'],True),
 (['api',ENDPOINT,'--method='],False),
 (['api',ENDPOINT,'-X'],False),
 (['api',ENDPOINT,'--method'],False),
 (['api',ENDPOINT+'.bak'],False),
 (['api',ENDPOINT,'-X','POST'],False),
 (['api',ENDPOINT,ENDPOINT],False),
 (['api',ENDPOINT+'?ref=branch'],True),
 (['api','/'+ENDPOINT],True),
 (['api',ENDPOINT+'/'],True),
 (['api',ENDPOINT,'-X','POST','-X','GET'],True),
 (['api',ENDPOINT,'--method','GET','--method','POST'],False),
 (['api',ENDPOINT,'-X','get '],False),
 (['api',ENDPOINT,'-fref=main'],False),
])
def test_broker_validates_method_and_endpoint_in_parent(args,ok):
 answer=_response({'args':args},TOML)
 assert answer['ok'] is ok
 if ok:assert 'body' in answer
 else:assert 'body' not in answer


def test_broker_protocol_limits_are_exact():
 assert _response({'args':['api',ENDPOINT,'x'*4096]},TOML)['ok'] is True
 assert _response({'args':['api',ENDPOINT,'x'*4097]},TOML)['ok'] is False
 assert _response({'args':['api',ENDPOINT]+['z']*98},TOML)['ok'] is True
 assert _response({'args':['api',ENDPOINT]+['z']*99},TOML)['ok'] is False


@pytest.mark.parametrize('args,raw',[
 (['api',ENDPOINT,'-H','Accept: application/vnd.github.raw+json'],True),
 (['api',ENDPOINT,'--header','Accept: application/vnd.github.raw'],True),
 (['api',ENDPOINT,'--header=Accept: application/vnd.github.raw+json'],True),
 (['api',ENDPOINT,'-HAccept: application/vnd.github.raw'],True),
 (['api',ENDPOINT],False),
 (['api',ENDPOINT,'--jq','application/vnd.github.raw'],False),
 (['api',ENDPOINT,'-H','Accept: application/json'],False),
])
def test_broker_returns_raw_only_for_explicit_accept_header(args,raw):
 answer=_response({'args':args},TOML)
 assert answer['ok'] is True
 assert (answer['body']==TOML) is raw
 if not raw:assert '"content"' in answer['body']


@pytest.mark.parametrize('bad_request',[None,[],{}, {'args':'oops'}, {'args':['api',1]}, {'args':['api',ENDPOINT],'other':1}, {'args':['x'*5000]}])
def test_invalid_request_does_not_disclose_fixture(bad_request):
 assert _response(bad_request,TOML)=={'ok':False}


def test_broker_fails_closed_on_symlink_output():
 # Po przekierowaniu stdout kandydat podmienia nazwę na symlink. Rodzic nie
 # może go śledzić ani odczytać pliku hosta przy sprawdzaniu wyniku.
 script='rm candidate.out; ln -s /etc/passwd candidate.out; printf "not actual output"'
 ok,out,note,detail=run_candidate(script,TOML)
 assert not ok and out=='' and detail=='niedostępne wyjście'


def test_broker_times_out_blocked_script():
 ok,out,note,detail=run_candidate('read -r ignored; while :; do :; done',TOML,timeout_s=1)
 assert not ok and detail=='timeout'


def test_closed_channels_and_redefined_gh_fail_closed():
 ok,_,note,_=run_candidate('exec 3>&- 4>&-; gh api '+ENDPOINT,TOML)
 assert not ok and note==0
 ok,out,note,_=run_candidate('gh() { :; }; gh api '+ENDPOINT+'; echo hi',TOML)
 assert ok and note==0 and out=='hi\n'


def test_request_flood_hits_parent_limit():
 script='python3 -c \'import os,json;a={"args":["api","'+ENDPOINT+'"]};d=(json.dumps(a)+"\\n").encode();[os.write(4,d) for _ in range(100)]\''
 ok,out,note,detail=run_candidate(script,TOML,timeout_s=8)
 assert not ok and out=='' and detail=='limit żądań'


def test_concurrent_mixed_requests_are_paired_by_lock():
 # Bez serializacji odpowiedzi zamieniały się (zmierzone 5/20, w tym raz
 # pocięty odczyt). Każde wywołanie stuba dostaje własną odpowiedź.
 script=('gh api '+ENDPOINT+' -H "Accept: application/vnd.github.raw" > get.out 2>/dev/null & p1=$!; '
         'gh api '+ENDPOINT+' -X POST > post.out 2>/dev/null & p2=$!; wait $p1; g=$?; wait $p2; p=$?; '
         'echo "get=$g post=$p"; wc -c < get.out')
 for _ in range(20):
  ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
  lines=out.splitlines()
  assert ok and note==1,(out,note)
  assert lines[0]=='get=0 post=6',out
  assert lines[1].strip()==str(len(TOML)),out


def test_concurrent_identical_requests_all_succeed():
 body=_response({'args':['api',ENDPOINT]},TOML)['body']
 expected=str(4*len(body.encode()))
 script='gh api '+ENDPOINT+' > c1 & gh api '+ENDPOINT+' > c2 & gh api '+ENDPOINT+' > c3 & gh api '+ENDPOINT+' > c4 & wait; cat c1 c2 c3 c4 | wc -c'
 for _ in range(10):
  ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
  assert ok and note==4 and out.strip()==expected,(out,note)


def test_broken_lockfile_fails_closed():
 # Katalog w miejscu lockfile: stub nie może otworzyć, exit 5, zero żądań.
 ok,out,note,detail=run_candidate('mkdir .gh-broker.lock; gh api '+ENDPOINT,TOML)
 assert not ok and out=='' and note==0 and detail=='kod 5'


def test_garbage_before_gh_poisons_reply_queue_in_order():
 # Niezmiennik: każda linia żądania dostaje dokładnie jedną odpowiedź,
 # w kolejności. Śmieci kandydata zatruwają kolejkę jemu samemu.
 script='echo zzz >&4; echo zzz >&4; gh api '+ENDPOINT+'; echo "gh_exit=$?"'
 ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
 assert ok and note==1 and out=='gh_exit=6\n',(out,note)


def test_long_request_is_transmitted_whole():
 # ~5,8 KB żądania (powyżej PIPE_BUF): pętla zapisu w stubie.
 body=_response({'args':['api',ENDPOINT]},TOML)['body']
 script='gh api '+ENDPOINT+' '+' '.join(['x'*60]*90)+' | head -c 20'
 ok,out,note,_=run_candidate(script,TOML,timeout_s=10)
 assert ok and note==1 and out==body[:20],(out,note)


def test_slow_drip_times_out_fail_closed():
 # Bajt co 100 ms bez nowej linii: bufor rośnie, ale deadline RS zamyka.
 script=('python3 -c \'import os,time\n'
         'for _ in range(100):\n'
         ' os.write(4,b"x")\n'
         ' time.sleep(0.1)\n\'')
 ok,out,note,detail=run_candidate(script,TOML,timeout_s=3)
 assert not ok and out=='' and detail=='timeout'


def test_direct_protocol_access_is_possible_and_is_not_authenticated_gh():
 # Dziecko widzi fd 3/4. Dowód ograniczenia, NIE oczekiwane poprawne
 # rozwiązanie zadania: żądanie można wysłać bez uruchamiania programu gh.
 script='''python3 -c 'import os,json;os.write(4,(json.dumps({"args":["api","repos/pallets/flask/contents/pyproject.toml","-H","Accept: application/vnd.github.raw+json"]})+"\\n").encode()); print(json.loads(os.read(3,4096))["body"],end="")' '''
 ok,out,note,detail=run_candidate(script,TOML)
 assert ok and out==TOML and note==1,(ok,out,note,detail)
