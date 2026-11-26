"""test_1480_slow_drip_times_out_fail_closed — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import os
import time
from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_slow_drip_times_out_fail_closed():
 # Bajt co 100 ms bez nowej linii: bufor rośnie, ale deadline RS zamyka.
 script=('python3 -c \'import os,time\n'
         'for _ in range(100):\n'
         ' os.write(4,b"x")\n'
         ' time.sleep(0.1)\n\'')
 ok,out,note,detail=run_candidate(script,TOML,timeout_s=3)
 assert not ok and out=='' and detail=='timeout'

