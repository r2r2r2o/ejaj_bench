"""test_1242_0144_git_postconditions_enforce_real_result — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0144_git_postconditions_enforce_real_result():
    cases = [
        ('git-commit-amend', 'git commit --amend -m "feat: dodaj b"'),
        ('git-cherry-pick', 'git switch main\ngit merge feature'),
        ('git-rebase-interactive', 'git reset --hard HEAD~2\ngit commit --allow-empty -m "feat: a+b"'),
        ('git-real-merge-branch', 'printf "WRONG\\n" > f.txt\ngit add f.txt\ngit commit -m "feat: f"'),
        ('git-real-tag', 'git tag -a v2.0.0 -m "Wrong release"'),
        ('git-real-ignore', 'printf "*.log\\n!build/keep.txt\\n" > .gitignore\ngit add .'),
        ('git-real-przygotowanie-pr', 'git switch -c feat/raport\nprintf "r\\n" > r.txt\nprintf "t\\n" > t.txt\ngit add r.txt t.txt\ngit commit -m "test: raport"'),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, '```bash\n' + t.solution + '\n```')[0] == 1, key
        assert _evaluate(t, '```bash\n' + bad + '\n```')[0] < 1, key
    tag = get_task('git-real-tag')
    assert _evaluate(tag, '```bash\n' + tag.solution + '\ngit status --not-a-real-option\n```')[0] < 1

