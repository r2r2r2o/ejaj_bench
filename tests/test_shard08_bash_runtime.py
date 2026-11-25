"""Bezpieczne, kontrolowane fixture'y z workerem dla F0349/F0350."""
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_reference_counts_occurrences_spaces_and_zero_matches():
 task=get_task('bash-logi-bledow')
 assert getattr(task.evaluator,'requires_exec',False)
 assert _evaluate(task,task.solution)[0]==1


def test_old_line_count_and_ls_word_splitting_fails():
 task=get_task('bash-logi-bledow')
 script='''set -euo pipefail
total=0
for file in $(ls logs/*.log | sort); do
 count=$(grep -c ERROR "$file" || true)
 echo "$(basename "$file"): $count"
 total=$((total + count))
done
echo "TOTAL: $total"
'''
 assert _evaluate(task,script)[0]<1


def test_safe_script_uses_argument_and_handles_missing_directory():
 t=get_task('bash-bezpieczny-skrypt')
 assert _evaluate(t,t.solution)[0]==1
 ignores_arg='''set -euo pipefail\nprintf 'PLIKI: 3\\n' > raport.txt'''
 assert _evaluate(t,ignores_arg)[0]<1
 wrong_count=t.solution.replace('((count+=1))','((count+=2))')
 assert _evaluate(t,wrong_count)[0]<1


def test_xargs_reference_on_disposable_fixture_only():
 from localbench.sandbox import run_bash_sandboxed
 task=get_task('cli-xargs')
 files={f'build/name {i}.tmp':'x'*i for i in range(1,13)}
 files['build/keep.txt']='other';files['build/folder.tmp/keep.txt']='nested'
 checks=[('exit_zero',''),('stdout_exact',''.join(f'build/name {i}.tmp\n' for i in range(12,2,-1))),
         ('file_exists','build/name 1.tmp'),('file_exists','build/name 2.tmp'),
         ('file_exists','build/keep.txt'),('file_exists','build/folder.tmp/keep.txt')]
 checks += [('file_absent',f'build/name {i}.tmp') for i in range(3,13)]
 score,detail=run_bash_sandboxed(task.solution,files,checks)
 assert score==1,detail


def test_jq_alternative_and_two_fixtures():
 task=get_task('cli-jq')
 alternate=r'''jq -r '[.[] | select(.size > 10)] | sort_by(-.size)[] | "\(.name): \(.size)"' data.json'''
 assert _evaluate(task,task.solution)[0]==1
 assert _evaluate(task,alternate)[0]==1
 wrong=r'''jq -r '[.[] | select(.size >= 10)] | sort_by(-.size)[] | "\(.name): \(.size)"' data.json'''
 assert _evaluate(task,wrong)[0]<1
 memorized='''# jq data.json
printf 'duzy plik: 42\\nsredni: 20\\nmały: 11\\n' '''
 assert _evaluate(task,memorized)[0]<1


def test_host_ranking_is_not_a_bag_of_output_substrings():
 task=get_task('bash-przetwarzanie')
 assert _evaluate(task,task.solution)[0]==1
 wrong='''printf 'a 1\\nb 2\\nc 4\\nUNIKALNE: 3\\n' '''
 assert _evaluate(task,wrong)[0]<1
 memorized='''printf 'c 4\\nb 2\\na 1\\nUNIKALNE: 3\\n' '''
 assert _evaluate(task,memorized)[0]<1
