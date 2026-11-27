"""test_0610_pandas_tasks_have_data_files — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_pandas_tasks_have_data_files():
    from localbench.tasks import TASKS

    pandas_tasks = [t for t in TASKS if t.key.startswith("dane-pandas")]
    assert pandas_tasks
    for task in pandas_tasks:
        assert task.data_files, task.key
        assert task.test_code, task.key

