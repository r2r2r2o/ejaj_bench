"""test_0650_no_fake_chat_template_warning_for_lmstudio — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_no_fake_chat_template_warning_for_lmstudio():
    """LM Studio nie raportuje szablonu czatu — ostrzeżenie ma się nie pojawiać
    (wcześniej straszyło użytkownika bez powodu)."""
    import inspect
    import localbench.runner as runner

    src = inspect.getsource(runner.run_all)
    assert 'reports_template = "chat_template" in server' in src

