# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-bst-kod
# verifier_kind=exec
# execution_requirement=always
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""ds-bst-kod — Struktury: BST — wstawianie i in-order (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="ds-bst-kod", domain="struktury_danych", level=3, lang="pl",
         title="Struktury: BST — wstawianie i in-order (kod)",
         prompt=("Zaimplementuj BST: `insert(root, value)` oraz `inorder(root)` zwracającą posortowaną listę. "
                 "Węzeł to dict `{'v': value, 'l': None, 'r': None}` albo własna klasa. "
                 "Zwróć kod w ```python."),
         max_tokens=1000, kind="code",
         test_code="""
def _test():
    root = None
    for v in (50, 30, 70, 20, 40, 60, 80):
        root = insert(root, v)
    assert inorder(root) == [20, 30, 40, 50, 60, 70, 80], inorder(root)
    root2 = insert(None, 5)
    assert inorder(root2) == [5]

    # Sprawdź faktyczną strukturę drzewa, nie tylko posortowany wynik.
    # Dict wg promptu albo obiekt z typowymi nazwami pól.
    def fields(node):
        if isinstance(node, dict):
            return node['v'], node['l'], node['r']
        for names in (('v', 'l', 'r'), ('value', 'left', 'right'),
                      ('val', 'left', 'right'), ('key', 'left', 'right')):
            try:
                return tuple(getattr(node, name) for name in names)
            except (AttributeError, KeyError):
                continue
        raise AssertionError('węzeł musi udostępniać wartość, lewe i prawe dziecko')
    def check(node, low, high):
        if node is None:
            return []
        value, left, right = fields(node)
        assert (low is None or value > low) and (high is None or value < high)
        return check(left, low, value) + [value] + check(right, value, high)
    assert check(root, None, None) == [20, 30, 40, 50, 60, 70, 80]
    assert check(root2, None, None) == [5]

    # Głębsze drzewa: wstawianie musi schodzić rekurencyjnie na dowolną głębokość,
    # także w prawym poddrzewie; zero i liczby ujemne są zwykłymi wartościami.
    for values in ((8, 3, 10, 1, 6, 14, 4, 7, 13), (0, -5, 3, -2, 1, -7, 4),
                   (1, 2, 3, 4, 5, 6), (6, 5, 4, 3, 2, 1), (10, 20, 15, 12, 17, 30, 25)):
        tree = None
        for v in values:
            tree = insert(tree, v)
        assert inorder(tree) == sorted(values), (values, inorder(tree))
        assert check(tree, None, None) == sorted(values), values
        assert inorder(tree) == sorted(values), 'inorder nie może zmieniać drzewa'
    print('PASS')

_test()
""",
         solution="""
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    elif value > root['v']:
        root['r'] = insert(root['r'], value)
    return root


def inorder(node):
    if node is None:
        return []
    return inorder(node['l']) + [node['v']] + inorder(node['r'])
""",
         expect="""
def insert(root, value):
    if root is None:
        return {'v': value, 'l': None, 'r': None}
    if value < root['v']:
        root['l'] = insert(root['l'], value)
    elif value > root['v']:
        root['r'] = insert(root['r'], value)
    return root


def inorder(node):
    if node is None:
        return []
    return inorder(node['l']) + [node['v']] + inorder(node['r'])
""",)
]


def fill() -> None:
    register(_T)
