"""test_0090_class_based_bst — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_class_based_bst():
    code='''
class Node:
 def __init__(self,value): self.value=value; self.left=None; self.right=None

def insert(root,value):
 if root is None: return Node(value)
 if value < root.value: root.left=insert(root.left,value)
 elif value > root.value: root.right=insert(root.right,value)
 return root

def inorder(root):
 if root is None: return []
 return inorder(root.left)+[root.value]+inorder(root.right)
'''
    assert _evaluate(get_task('ds-bst-kod'),code)[0]==1

