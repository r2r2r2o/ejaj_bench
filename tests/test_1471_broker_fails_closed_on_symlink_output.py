"""test_1471_broker_fails_closed_on_symlink_output — wyodrębnione z tests/test_shard08_gh_broker_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks._internal.shard08_gh_broker import run_candidate

TOML='[project]\nname="broker-secret-example"\nrequires-python=">=3.73"\n'


def test_broker_fails_closed_on_symlink_output():
 # Po przekierowaniu stdout kandydat podmienia nazwę na symlink. Rodzic nie
 # może go śledzić ani odczytać pliku hosta przy sprawdzaniu wyniku.
 script='rm candidate.out; ln -s /etc/passwd candidate.out; printf "not actual output"'
 ok,out,note,detail=run_candidate(script,TOML)
 assert not ok and out=='' and detail=='niedostępne wyjście'

