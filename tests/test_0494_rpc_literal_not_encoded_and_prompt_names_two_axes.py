"""test_0494_rpc_literal_not_encoded_and_prompt_names_two_axes — wyodrębnione z tests/test_audit_replay_0272_0286.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_rpc_literal_not_encoded_and_prompt_names_two_axes():
    t=get_task('soap-pulapka-document-literal')
    assert 'rpc/literal' in t.solution and 'niezależną oś' in t.prompt

