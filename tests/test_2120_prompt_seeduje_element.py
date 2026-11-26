"""test_2120_prompt_seeduje_element — wyodrębnione z tests/test_shard10_f0511_struct_seed.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("cs-h-struct-mutacja")


def test_prompt_seeduje_element():
    prompt = TASK.prompt or ""
    assert "new Point(1, 2)" in prompt and "mutowalna" in prompt

