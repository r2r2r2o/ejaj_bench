"""F0323: ograniczona statyczna rubryka, bez żywego GitHub ani wykonania kodu."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate
from localbench.scoring import effective_score


def evaluate(s):return _evaluate(get_task('gh-pr-analiza'),s)[0]


def test_reference():
 t=get_task('gh-pr-analiza')
 assert evaluate(t.solution)==1
 assert '1000' in t.prompt

@pytest.mark.parametrize('commands',[
 "gh pr list --repo django/django --state closed --label async --search 'closed:2025-01-01..2025-12-31' --limit 1000\ngh pr diff 12345 --repo django/django --name-only",
 "gh pr list -Rdjango/django -sall -lasync -S'closed:2025-01-01..2025-12-31' -L1000 --json number,title\ngh pr view -Rdjango/django 12345 --json files",
 "gh pr list --repo=django/django --state=all --label=async --search='closed:2025-01-01..2025-12-31 is:pr' --limit=1000 --json=number,title\ngh pr view 12345 --repo=django/django --json=files",
])
def test_complete_supported_alternatives(commands):
 assert evaluate('```bash\n'+commands+'\n```\nGdy wyników ponad 1000, podziel zakres dat na mniejsze. Powyżej 100 plików użyj stronicowania.')==1

@pytest.mark.parametrize('old,new',[
 ('--state all','--state merged'),
 ('django/django','foo/bar'),('--label async','--label bug'),
 ('2025-01-01..2025-12-31','2024-01-01..2024-12-31'),
 ('2025-01-01..2025-12-31','2025-01-01..2025-06-30'),
 ('12345','42'),('number,title','number'),('--limit 1000','--limit 30'),
 ('closed:2025-01-01..2025-12-31','closed:2025-01-01..2025-12-31 author:alice'),
 (".files[].path",".files[0].path"),
 ('--json number,title','--json number,title --json number'),
 ("--limit 1000 --json", "--limit 1000 --author someone --json"),
 ("--jq '.files[].path'", "--jq '.files[].path' | head -n 1"),
])
def test_missing_or_narrowed_requirements_not_full(old,new):
 t=get_task('gh-pr-analiza'); text=t.solution.replace(old,new)
 assert effective_score(evaluate(text))==0


@pytest.mark.parametrize('state',['--state open',''])
def test_gh_246_closed_search_supersedes_default_open(state):
 t=get_task('gh-pr-analiza')
 assert evaluate(t.solution.replace('--state all',state))==1


def test_alias_and_explicit_public_host():
 t=get_task('gh-pr-analiza')
 s=t.solution.replace('gh pr list','gh pr ls').replace('django/django','github.com/django/django')
 assert evaluate(s)==1


def test_missing_limit_warning_and_comments_only():
 t=get_task('gh-pr-analiza'); cmds=t.solution.split('```')[1]
 assert effective_score(evaluate('```'+cmds+'```'))==0
 comments='```bash\n'+'\n'.join('# '+line for line in cmds.splitlines())+'\n```\nPodziel zakresy ze względu na limit 1000.'
 assert effective_score(evaluate(comments))==0


@pytest.mark.parametrize('separator',['\n\n',';\n','\n# komentarz\n'])
def test_blank_lines_and_semicolons_between_commands(separator):
 t=get_task('gh-pr-analiza')
 text=t.solution.replace('\ngh pr view',separator+'gh pr view')
 assert evaluate(text)==1


def test_dead_code_does_not_pass():
 t=get_task('gh-pr-analiza');text=t.solution.replace('```bash\n','```bash\nif false; then\n').replace('\n```','\nfi\n```',1)
 assert effective_score(evaluate(text))==0


def test_broken_shell_quotes_do_not_raise():
 assert evaluate("```bash\ngh pr list 'unclosed\n```\nPodziel limit 1000.")<1


def test_commands_rejects_huge_scripts_in_bounded_time():
 import time
 from localbench.tasks._shard08_gh_pr import _commands
 assert len(_commands('echo '+'z'*99995))==1
 assert _commands('echo '+'z'*99996)==[]
 t0=time.monotonic()
 assert _commands('w'*2000000)==[]
 assert time.monotonic()-t0<5
