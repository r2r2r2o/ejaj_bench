"""test_1173_0010_dotnet_missing_is_infrastructure — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def test_0010_dotnet_missing_is_infrastructure(monkeypatch):
    from localbench import csharp_linq
    from localbench.client import LLMError
    monkeypatch.setattr(csharp_linq.shutil, 'which', lambda name: None)
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(get_task('cs-linq'), get_task('cs-linq').solution, cs_compile=True)

