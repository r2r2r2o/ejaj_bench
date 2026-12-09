"""test_1272_bash_missing_interpreter_is_infrastructure — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.

Odstępstwo (2026-12-09): symulacja była starsza niż badany kontrakt. `worker_run`
zwracał `CompletedProcess(rc=1, stderr='COM+ launch error')` — taki kształt nie
istnieje już w kodzie: launcher workera weryfikuje `exec` PRZED przekazaniem
robotnika i zgłasza `WorkerUnavailable` (`isolated_worker.spawn`), a brak
interpretera nigdy nie zgłasza się tekstem „COM+” (w `localbench/` nie ma takiej
frazy). rc=1 jest dziś zwykłym wynikiem skryptu kandydata, więc test czekał na
wyjątek, którego żadna ścieżka nie podnosi. Symulujemy sygnał aktualny i dodajemy
przypadek kontrastowy, żeby naprawa nie zamieniła każdej porażki skryptu w POMINIĘTE.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
import subprocess

def test_bash_missing_interpreter_is_infrastructure(monkeypatch):
    import subprocess
    from localbench import sandbox
    from localbench.quality import LLMError
    from localbench.isolated_worker import WorkerUnavailable

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)

    def brak_interpretera(*a, **kw):
        raise WorkerUnavailable("bash: nie można uruchomić interpretera powłoki")

    monkeypatch.setattr(sandbox, 'worker_run', brak_interpretera)
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(get_task('linux-bash-real-rename'), 'echo OK')


def test_zwykla_porazka_skryptu_kandydata_nie_jest_infrastruktura(monkeypatch):
    """rc!=0 z pustym stderr to zła odpowiedź modelu — musi zostać oceniona."""
    from localbench import sandbox

    monkeypatch.setattr(sandbox, 'require_host_isolation', lambda: None)
    monkeypatch.setattr(sandbox, 'worker_run',
                        lambda *a, **kw: subprocess.CompletedProcess(a[0], 1, '', ''))
    ocena, detal = _evaluate(get_task('linux-bash-real-rename'),
                             'for f in raport-*.txt; do cp "$f" "$f.bak"; done')
    assert ocena < 2 / 3, f"skrypt niespełniający warunków nie może zaliczać: {detal}"
