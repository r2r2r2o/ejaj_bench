"""test_0168_imported_builtins_disables_discarded_locals_shortcut — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_imported_builtins_disables_discarded_locals_shortcut():
    code='''import heapq as h
import builtins
def top_k(xs,k):
 r=h.nlargest(k,xs)
 locals()
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert heapq_call_in_top_k(code)

