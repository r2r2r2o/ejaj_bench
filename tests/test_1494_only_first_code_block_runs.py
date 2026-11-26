"""test_1494_only_first_code_block_runs — wyodrębnione z tests/test_shard08_gh_contents_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_only_first_code_block_runs():
 # Kontrakt anty-shotgun: działa wyłącznie pierwszy blok kodu.
 # Rozwiązanie w drugim bloku (po TOML-u) nie jest wykonywane.
 t=get_task('gh-znajdz-konfiguracje')
 inner=t.solution.split('```bash\n',1)[1].rsplit('```',1)[0]
 second='Oczekiwany plik:\n```toml\n[project]\nname="x"\n```\nRozwiązanie:\n```bash\n'+inner+'```\n?ref=b'
 assert _evaluate(t,second)[0]==0
 first='```bash\n'+inner+'```\nAlternatywa:\n```bash\ngh api zly/endpoint\n```\n?ref=b'
 assert _evaluate(t,first)[0]==1

