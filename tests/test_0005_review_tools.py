"""Regresje oceny odpowiedzi o tar, Bash i Dockerfile."""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_review_tools(old_review_answers):
    tar = get_task('tool-u-tar-przyrostowy')
    pipe = get_task('tool-u-pipefail-kod-wyjscia')
    docker = get_task('tool-dockerfile')
    assert tar is not None and pipe is not None and docker is not None
    for t in (tar, pipe, docker):
        assert t.solution is not None, t.key
        assert _evaluate(t, t.solution)[0] == 1, t.key
        assert _evaluate(t, t.prompt)[0] < .5, t.key
    for t in (tar, pipe):
        assert _evaluate(t, old_review_answers[t.key])[0] < 2/3, t.key
    bad = '```dockerfile\nFROM python:3.12\nCOPY requirements.txt /app/requirements.txt\nUSER root\nCMD ["python", "/app/app.py"]\n```'
    assert _evaluate(docker, bad)[0] < 2/3
    solution = docker.solution
    assert solution is not None
    for mutant in (solution.replace('3.12-slim','3.12'), solution.replace('USER app','USER root'), solution.replace('RUN pip install --no-cache-dir -r requirements.txt','RUN echo requirements.txt')):
        assert _evaluate(docker, mutant)[0] < 2/3

