"""Lekkie testy przygotowanych fragmentów; nie zastępują RPC i pełnej bramki."""
import contextlib
import io


def check_code(task, code, passes):
    if code.startswith('```python'):
        code = code.split('\n', 1)[1].rsplit('```', 1)[0]
    env = {'__name__': '__candidate__'}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(code, env)
            exec(task.test_code, env)
    except (AssertionError, NameError, TypeError, KeyError):
        assert not passes, task.key
    else:
        assert passes, task.key


def run(tasks, named):
    correct = r'(?P<date>\d{4}-\d{2}-\d{2}) (?P<severity>[A-Z]+) user=(?P<username>\w+)'
    wrong = r'(?P<data>)(?P<poziom>)(?P<user>)'
    assert named('```regex\n'+correct+'\n```\nPola odczytasz przez m.groupdict().')[0] == 1
    assert named('```regex\n'+wrong+'\n```\nPola odczytasz przez m.groupdict().')[0] == 0
    assert named(tasks['rx-nazwane-grupy'].solution)[0] == 1
    assert named(tasks['rx-nazwane-grupy'].prompt)[0] == 0
    for key in ('rx-kody-pl','rx-sub-cenzura','rx-replace-format','v-top-regex-email'):
        check_code(tasks[key], tasks[key].solution, True)
    check_code(tasks['rx-kody-pl'], "RE = r'\\b\\d{2}-\\d{3}\\b'", False)
    check_code(tasks['rx-kody-pl'], "import re\npattern=r'\\b\\d{2}-\\d{3}\\b'\ndef kody(text): return re.findall(pattern,text)", True)
    check_code(tasks['rx-sub-cenzura'], "def censor(text):\n if text == 'Ile masz lat?': return text\n return '******'", False)
    check_code(tasks['rx-replace-format'], "def fix_dates(text): return text.replace('05.03.2024','2024-03-05').replace('31.12.2026','2026-12-31')", False)
    check_code(tasks['v-top-regex-email'], 'print(True)\nprint(False)\nprint(False)', False)
