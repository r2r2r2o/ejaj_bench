"""test_1238_0145_git_required_actions — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0145_git_required_actions():
    cases = [
        ('git-stash', '```bash\ngit stash push -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```', '```bash\ngit stash push -u -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```'),
        ('git-tag', '```bash\ngit tag -a v9.0.0 -m "Other release"\ngit push origin v9.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.', '```bash\ngit tag -a v1.0.0 -m "Release 1.0.0"\ngit push origin v1.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.'),
        ('basic-git-init', '```bash\ngit init\ngit add README.md\ngit commit -m other\n```', '```bash\ngit init\ngit add .\ngit commit -m init\n```'),
        ('git-merge-conflict', '```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\n# W razie problemów:\ngit merge --abort\n```', '```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\ngit merge --continue\ngit merge --abort\n```'),
    ]
    for key, bad, good in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1, (key, _evaluate(task,good))
        assert _evaluate(task, bad)[0] < 1, (key, _evaluate(task,bad))
        assert _evaluate(task, task.solution)[0] == 1, (key, _evaluate(task,task.solution))

