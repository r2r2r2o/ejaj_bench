"""test_1508_commands_rejects_huge_scripts_in_bounded_time — wyodrębnione z tests/test_shard08_gh_pr_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import time

def test_commands_rejects_huge_scripts_in_bounded_time():
 import time
 from localbench.tasks._internal.shard08_gh_pr import _commands
 assert len(_commands('echo '+'z'*99995))==1
 assert _commands('echo '+'z'*99996)==[]
 t0=time.monotonic()
 assert _commands('w'*2000000)==[]
 assert time.monotonic()-t0<5

