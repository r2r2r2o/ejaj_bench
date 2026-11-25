"""Zmienna nazwa i pusty zbiór plików .log."""
from localbench.tasks import get_task
from localbench.quality import _evaluate


def test_reference():
 t=get_task('bash-logi-bledow');assert _evaluate(t,t.solution)[0]==1


def test_fixed_output_cannot_pass():
 t=get_task('bash-logi-bledow')
 bad="printf 'a b.log: 3\\napp.log: 1\\nzero.log: 0\\nTOTAL: 4\\n'"
 assert _evaluate(t,bad)[0]<1


def test_no_nullglob_fails_empty_directory():
 t=get_task('bash-logi-bledow');bad=t.solution.replace('shopt -s nullglob dotglob','shopt -s dotglob')
 assert _evaluate(t,bad)[0]<1
