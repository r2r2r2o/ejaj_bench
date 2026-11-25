from fractions import Fraction
from localbench.tasks import get_task
from localbench.quality import _evaluate
import subprocess

def score(key,text): return _evaluate(get_task(key),text)[0]

def test_references_and_prompt():
 for key in ('edge-falsy-zero','u-top-monty-hall','linux-edge-exit-code','linux-h-priorytet-przekierowan'):
  t=get_task(key)
  assert score(key,t.solution)==1,(key,t.solution)
  assert score(key,t.prompt)<2/3,key

def test_active_overrides_and_selected_bad_answers():
 t=get_task('edge-falsy-zero');assert score(t.key,t.solution.replace('?? 0','?? 10'))<2/3
 t=get_task('linux-edge-exit-code');assert score(t.key,t.solution.replace('ostatniego od prawej niezerowego','pierwszego niezerowego'))<2/3
 t=get_task('linux-h-priorytet-przekierowan');bad=t.solution.replace('celu deskryptora 1 na miejsce deskryptora 2','celu deskryptora 2 na miejsce deskryptora 1');assert score(t.key,bad)<2/3
 assert score('u-top-monty-hall','P: 50%')<2/3

def test_monty_prompt():
 prompt=get_task('u-top-monty-hall').prompt
 for part in ('jednakowo prawdopodobny','zawsze otwiera','zawsze proponuje zmianę','równomiernie losowo'): assert part in prompt
 assert Fraction(1,1)/(1+Fraction(1,2))==Fraction(2,3)

def test_real_bash_pipefail():
 result=subprocess.run(['bash','-c','(exit 7) | (exit 3) | (exit 0); echo "$?"; set -o pipefail; (exit 7) | (exit 3) | (exit 0); echo "$?"'],capture_output=True,text=True,check=True)
 assert result.stdout.splitlines()==['0','3']
