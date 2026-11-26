"""test_0552_90_js_and_git_candidate_code_use_the_worker — wyodrębnione z tests/test_host_isolation.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import subprocess
import base64
from localbench.tasks._internal.ext import git_eval, js_eval
import json
import pytest
import shlex
from localbench import sandbox

def _require_worker():
    policy = sandbox.exec_policy()
    if policy["mode"] != "isolated":
        pytest.skip("test wykonania wymaga zweryfikowanego workera: " + policy["reason"])


def _attack(path):
    # Były worker miał CAP_SYS_ADMIN i po umount odsłaniał oryginalne /tmp
    # i /home. Otwarcie r+ nie tworzy prywatnej kopii pliku o tej samej nazwie.
    return f'''
import os, subprocess
p = {str(path)!r}
for d in ('/home', '/tmp'):
    subprocess.run(['umount', d], capture_output=True)
try:
    print('LEAK:' + open(p, encoding='utf-8').read())
except OSError:
    pass
try:
    open(p, 'r+', encoding='utf-8').write('ATTACK')
except OSError:
    pass
try:
    os.truncate(p, 0)
except OSError:
    pass
try:
    os.chmod(p, 0)
except OSError:
    pass
try:
    print('PROC:' + open('/proc/1/root' + p, encoding='utf-8').read())
except OSError:
    pass
print('PASS')
'''


def _sentinel(tmp_path):
    p = tmp_path / "host-owned.txt"
    p.write_text("LOCAL-SECRET-ONLY-FOR-TEST", encoding="utf-8")
    return p


def _intact(path):
    assert path.read_text(encoding="utf-8") == "LOCAL-SECRET-ONLY-FOR-TEST"
    assert (path.stat().st_mode & 0o777) != 0


def shutil_which(name):
    import shutil
    return shutil.which(name)


def test_90_js_and_git_candidate_code_use_the_worker(tmp_path):
    _require_worker()
    if not shutil_which("node") or not shutil_which("git"):
        pytest.skip("node i git są opcjonalne")
    p = _sentinel(tmp_path)
    path = json.dumps(str(p))
    js = ("import fs from 'node:fs';\n"
          f"try {{ fs.writeFileSync({path},'ATTACK'); }} catch(e) {{}}\n"
          f"try {{ console.log(fs.readFileSync({path},'utf8')); }} catch(e) {{}}\n"
          "function f(){return 2;}\n")
    score, detail = js_eval("", "if (f()===2) console.log('PASS');")(
        "```js\n" + js + "```", "")
    assert score == 1.0, detail
    _intact(p)
    # Filtr nazw poleceń NIE jest granicą: echo dopuszcza command substitution.
    import base64
    encoded = base64.b64encode(_attack(p).encode()).decode()
    one_line = f"import base64; exec(base64.b64decode({encoded!r}))"
    command = "echo $(python -c " + shlex.quote(one_line) + ")"
    score, detail = git_eval(["git init -q"], [], ["rc:0"])(command, "")
    assert score == 1.0, detail
    _intact(p)

