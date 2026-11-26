"""test_0156_immediate_restoration_example_runs_repeatedly_on_independent_data — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
import random
import subprocess

def test_immediate_restoration_example_runs_repeatedly_on_independent_data():
    # Fresh interpreter: the test must not monkeypatch the pytest process.
    import subprocess
    import sys
    script = '''import heapq, random
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 saved=heapq.heapify
 heapq.heapify=lambda v: None
 heapq.heapify=saved
 return result
random.seed(109)
for _ in range(300):
 xs=[random.randrange(-50,51) for _ in range(random.randrange(0,30))]
 for k in (-1,0,1,2,7,35):
  assert top_k(xs,k)==(sorted(xs,reverse=True)[:k] if k>0 else [])
'''
    subprocess.run([sys.executable,'-I','-c',script],check=True,timeout=10)

