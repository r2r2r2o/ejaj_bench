"""test_1544_f0354_prose_without_script_capped — wyodrębnione z tests/test_shard08_prompt_guards_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0354_prose_without_script_capped():
    t = get_task("pwsh-erroraction")
    prose = (
        "Ustaw $ErrorActionPreference = 'Stop', użyj try/catch/finally, "
        "w catch zapisz $_.Exception.Message i zrób exit 1."
    )
    assert _evaluate(t, prose)[0] <= 0.5

