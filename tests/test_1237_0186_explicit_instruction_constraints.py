"""test_1237_0186_explicit_instruction_constraints — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0186_explicit_instruction_constraints():
    cases = [
        ('instr-3-slowa', 'Niebo jest niebieskie.', 'Niebo jest niebieskie'),
        ('instr-json', '```json\n{"pierwiastek":"żelazo","symbol":"Fe"}\n```', '{"pierwiastek":"żelazo","symbol":"Fe"}'),
        ('instr-zakaz', 'Kot śpi. Kot mruczy.', 'Kot chodzi po dachu.'),
        ('instr-format-tabela', '| Narzędzie | Zastosowanie | Uwagi |\n|---|---|---|\n| git | kontrola wersji | historia |\n| docker | konteneryzacja | obrazy |\n| pytest | testy | asercje |\n| ruff | lintowanie | styl |', '| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy |'),
        ('instr-wyklucz', 'API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego. API ułatwia też integrację systemów.', 'API to zestaw reguł komunikacji między systemami. Pozwala im wymieniać dane.'),
        ('instr-priorytet', 'The result is 4.', 'Wynik to 4.'),
    ]
    for key, bad, good in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1, key
        assert _evaluate(task, bad)[0] < 1, key
        assert _evaluate(task, task.solution)[0] == 1, key

