"""Oryginalne obserwacje przez aktywny rejestr oraz rzeczywiste Bash i GNU tar."""
import json
from pathlib import Path
import shutil
import subprocess
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

CASES=json.loads((Path(__file__).parent/'f0200_f0201_f0216_f0217_original.json').read_text())

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['label'])
def test_report_observation(case):
    score,_=_evaluate(get_task(case['key']),case['answer'])
    assert (score>=2/3) == (case['label']=='correct-rightmost')

@pytest.mark.parametrize('key',['llm-kontekst-okno','llm-lora','tool-u-tar-przyrostowy','tool-u-pipefail-kod-wyjscia'])
def test_active_reference_and_prompt(key):
    t=get_task(key)
    assert _evaluate(t,t.solution)[0]>=2/3
    assert _evaluate(t,t.prompt)[0]<2/3

@pytest.mark.skipif(not shutil.which('bash'),reason='Bash niedostępny')
def test_pipeline_real_bash():
    script='(exit 7) | (exit 3) | true; echo "$?"; set -o pipefail; (exit 7) | (exit 3) | true; echo "$?"; true | true; echo "$?"'
    p=subprocess.run(['bash','--noprofile','--norc','-c',script],capture_output=True,text=True,check=True,timeout=5)
    assert p.stdout.splitlines()==['0','3','0']

@pytest.mark.skipif(not shutil.which('tar'),reason='tar niedostępny')
def test_incremental_gnu_tar_deletion(tmp_path):
    if 'GNU tar' not in subprocess.run(['tar','--version'],capture_output=True,text=True,check=True).stdout:
        pytest.skip('test dotyczy wyłącznie GNU tar')
    src=tmp_path/'src';src.mkdir(); (src/'keep').write_text('keep'); (src/'gone').write_text('gone')
    restore=tmp_path/'restore';restore.mkdir(); snap=tmp_path/'state.snar'
    full=tmp_path/'full.tar'; inc=tmp_path/'inc.tar'
    def tar(*args):
        subprocess.run(['tar',*map(str,args)],check=True,capture_output=True,timeout=10)
    tar('--listed-incremental='+str(snap),'-cf',full,'-C',src,'.')
    (src/'gone').unlink();(src/'new').write_text('new')
    tar('--listed-incremental='+str(snap),'-cf',inc,'-C',src,'.')
    tar('--listed-incremental=/dev/null','-xf',full,'-C',restore)
    assert sorted(p.name for p in restore.iterdir())==['gone','keep']
    (restore/'unrelated').write_text('only inside test temporary directory')
    tar('--listed-incremental=/dev/null','-xf',inc,'-C',restore)
    assert sorted(p.name for p in restore.iterdir())==['keep','new']

@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Streszcz prompt o jeden token, a streaming rozwiąże problem długości kontekstu.',
 'Przekroczony limit 9000 > 8192. Skróć prompt o jeden token, a streaming umożliwi obsłużenie 8999 tokenów.',
])
def test_context_small_reduction_and_streaming_do_not_fit(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

@pytest.mark.parametrize('answer',[
 'LoRA to macierze A i B r=16. Zamrożone są adaptery, a wszystkie bazowe wagi są trenowane. QLoRA: NF4 4-bit, redukcja poniżej 1%.',
 'LoRA to macierze A i B r=16. Adaptery są zamrożone, a bazowe wagi są trenowane. QLoRA: NF4 4-bit, redukcja poniżej 1%.',
])
def test_lora_passive_swapped_roles(answer):
    assert _evaluate(get_task('llm-lora'),answer)[0]<2/3

def test_lora_correct_passive_negation():
    t=get_task('llm-lora')
    assert _evaluate(t,t.solution+' Adaptery nie są zamrożone, bazowe wagi nie są trenowane.')[0]>=2/3

@pytest.mark.parametrize('sentence',[
 'Adaptery są zamrożone, bazowe wagi nie są trenowane.',
 'Zamrożone są adaptery.',
 'Bazowe wagi są trenowane.',
])
def test_one_lora_reversal_is_sufficient(sentence):
    t=get_task('llm-lora')
    assert _evaluate(t,t.solution+' '+sentence)[0]<2/3

@pytest.mark.parametrize('text',[
 'Kod potoku pochodzi z ostatniego etapu; set -o pipefail zwraca kod pierwszego od lewej etapu zakończonego błędem.',
 'Bez pipefail zwraca status ostatniego. Z set -o pipefail zwraca status pierwszego polecenia, które zakończyło się błędem.',
])
def test_pipefail_leftmost_wrong_paraphrases(text):
    assert _evaluate(get_task('tool-u-pipefail-kod-wyjscia'),text)[0]<2/3

@pytest.mark.parametrize('text',[
 'Domyślnie decyduje ostatni etap, a pipefail zwraca status najbardziej z prawej polecenia, które zakończyło się błędem; jeśli żaden nie zawiódł, zwraca zero.',
 'Domyślnie ostatni etap. Z pipefail decyduje pierwszy od prawej niezerowy status, a przy samych sukcesach zero.',
])
def test_pipefail_rightmost_alternatives(text):
    assert _evaluate(get_task('tool-u-pipefail-kod-wyjscia'),text)[0]>=2/3

@pytest.mark.parametrize('contradiction',[
 'Usunięte pliki pozostaną w katalogu po przywróceniu przyrostowej kopii.',
 'Przy odtwarzaniu przyrostu skasowane pliki nie są usuwane z katalogu docelowego.',
])
def test_tar_incorrect_deleted_file_paraphrases(contradiction):
    t=get_task('tool-u-tar-przyrostowy')
    assert _evaluate(t,t.solution+' '+contradiction)[0]<2/3

def test_tar_no_blanket_ban_for_plain_extraction():
    t=get_task('tool-u-tar-przyrostowy')
    answer=t.solution+' Przy zwykłej ekstrakcji nieprzyrostowej usunięte pliki pozostaną w katalogu.'
    assert _evaluate(t,answer)[0]>=2/3

def test_context_one_real_solution_and_streaming_is_insufficient():
    answer='Przekroczony limit 9000 > 8192. Streszcz prompt tak, aby zmieścić się w oknie; włącz też streaming.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

def test_context_actual_two_remedies():
    t=get_task('llm-kontekst-okno')
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt co najmniej o 808 tokenów lub użyj większego okna kontekstu.'
    assert _evaluate(t,answer)[0]==1


def test_context_two_remedies_plus_streaming():
    t=get_task('llm-kontekst-okno')
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt o 808 tokenów albo użyj większego okna. Streaming nie zwiększa okna.'
    assert _evaluate(t,answer)[0]>=2/3

def test_context_insufficient_cut_even_with_another_option():
    answer='Przekroczenie limitu 9000 > 8192. Streszcz prompt o jeden token albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

def test_context_explicitly_identifies_small_cut_as_inadequate():
    answer='Przekroczenie limitu 9000 > 8192. Nie wystarczy skrócić prompt o jeden token. Streszcz prompt o 808 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3

@pytest.mark.parametrize('claim',[
 'Llama wymaga osobnej umowy po przekroczeniu 100 mln użytkowników.',
 'Llama wymaga licencji dla co najmniej 700 mln użytkowników.',
])
def test_llama3_wrong_threshold_or_inclusive_boundary(claim):
    t=get_task('llm-mit-apache')
    assert _evaluate(t,t.solution+' '+claim)[0]<2/3

def test_llama3_reference_and_correction():
    t=get_task('llm-mit-apache')
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.solution+' Próg nie wynosi 100 mln.')[0]==1
    assert 'Meta Llama 3' in t.prompt and '2024' in t.prompt

@pytest.mark.parametrize('amount,accepted',[(1,False),(500,False),(807,False),(808,True),(1000,True)])
def test_context_explicit_reduction_boundary(amount,accepted):
    answer=f'Przekroczenie limitu 9000 > 8192. Streszcz prompt o {amount} tokenów albo użyj większego okna.'
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is accepted

def test_context_approximate_insufficient_reduction_is_not_accepted():
    answer='Przekroczony limit 9000 > 8192. Streszcz prompt o około 100 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3


@pytest.mark.parametrize("amount,acceptable",[(100,False),(500,False),(807,True)])
def test_context_approximation_conservative(amount,acceptable):
    answer=f"Przekroczony limit 9000 > 8192. Streszcz prompt o około {amount} tokenów albo użyj większego okna."
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is acceptable


@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 1 token, ale skróć prompt o 2 tokeny albo użyj większego okna.',
 'Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów, albo skróć prompt o 1 token i użyj większego okna.',
])
def test_context_denial_of_one_cut_does_not_exempt_a_second_bad_cut(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3

@pytest.mark.parametrize('answer',[
 'Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 1 token, lecz skróć prompt o 808 tokenów albo użyj większego okna.',
 'Przekroczony limit 9000 > 8192. Skrócenie promptu o 1 token nie wystarczy, ale skróć prompt o 808 tokenów albo użyj większego okna.',
])
def test_context_rejected_small_cut_plus_two_valid_remedies(answer):
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3


def test_context_denied_unspecified_cut_does_not_mask_second_concrete_cut():
    answer='Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt, lecz skróć prompt o 2 tokeny albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3


def test_context_elliptic_alternative_with_small_cut():
    answer='Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów lub o 1 token i użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]<2/3


@pytest.mark.parametrize('tail',[
 'albo o 1 token więcej',
 'lub o 1 token mniej',
 'lub o 900 tokenów',
])
def test_context_elliptic_comparison_and_valid_cut_not_misread(tail):
    answer=f'Przekroczony limit 9000 > 8192. Skróć prompt o 1000 tokenów {tail} albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3


def test_context_negated_elliptic_cuts_are_not_recommended():
    answer='Przekroczony limit 9000 > 8192. Nie wystarczy skrócić prompt o 100 tokenów lub o 1 token. Skróć prompt o 808 tokenów albo użyj większego okna.'
    assert _evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3


@pytest.mark.parametrize('phrase,accepted',[
 ('1 token więcej niż 1000',True),
 ('1 token mniej niż 1000',True),
 ('1 token więcej niż 2',False),
 ('1 token mniej niż 808',False),
 ('1 token więcej niż poprzednio',True),
 ('1 token więcej niż 1 tysiąc',True),
 ('1 token mniej niż 1 tysiąc',True),
 ('1 token więcej niż 0 tysięcy',False),
])
def test_context_comparative_cut_is_not_literal_one_token(phrase,accepted):
    answer=f'Przekroczony limit 9000 > 8192. Skróć prompt o {phrase} i użyj większego okna.'
    assert (_evaluate(get_task('llm-kontekst-okno'),answer)[0]>=2/3) is accepted
