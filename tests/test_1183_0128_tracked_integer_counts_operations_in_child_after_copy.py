"""test_1183_0128_tracked_integer_counts_operations_in_child_after_copy — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0128_tracked_integer_counts_operations_in_child_after_copy():
    from localbench.sandbox import run_python_sandboxed
    code = '''def exercise(nums):
    copied = list(nums)
    return sum(copied[i] + copied[j] for i in range(len(copied)) for j in range(i+1, len(copied)))
'''
    check = '''
nums = _rpc_tracked_list(list(range(120)))
assert exercise(nums) == 849660
assert nums.ops == 7140
assert nums.reads == 120
'''
    result = run_python_sandboxed(code, check, None, timeout_s=20)
    assert result['passed'], result

