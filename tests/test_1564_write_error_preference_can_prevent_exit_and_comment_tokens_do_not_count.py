"""test_1564_write_error_preference_can_prevent_exit_and_comment_tokens_do_not_count — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_write_error_preference_can_prevent_exit_and_comment_tokens_do_not_count():
 t=get_task('pwsh-erroraction')
 unsafe="$ErrorActionPreference = 'Stop'\ntry { Get-Item missing } catch { Write-Error $_.Exception.Message; exit 1 } finally { Write-Verbose 'cleanup' }"
 assert _evaluate(t,unsafe)[0]<1
 assert _evaluate(t,t.solution)[0]==1

