"""test_1388_aws_comment_lexer_preserves_hash_in_quotes — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_aws_comment_lexer_preserves_hash_in_quotes():
    from localbench.tasks._internal.shard07_cloud import _shell_without_comments
    assert _shell_without_comments("echo '# not a comment' # real comment\n") == "echo '# not a comment' \n"

