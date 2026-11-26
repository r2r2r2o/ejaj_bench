"""test_0166_discarded_locals_witness_produces_sort_based_result_independently — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sys
import random
import subprocess

def test_discarded_locals_witness_produces_sort_based_result_independently():
    # The expected-failure witness really returns sorted output on varied inputs;
    # this independently establishes the runnable example, not a semantic proof.
    import subprocess
    import sys
    script = '''import heapq, random
def top_k(xs,k):
 r=heapq.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out
random.seed(187)
for _ in range(250):
 xs=[random.randrange(-100,101) for _ in range(random.randrange(30))]
 for k in (-1,0,1,3,31):
  assert top_k(xs,k)==(sorted(xs,reverse=True)[:k] if k>0 else [])
'''
    subprocess.run([sys.executable,'-I','-c',script],check=True,timeout=10)

