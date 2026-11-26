"""test_1234_0190_instruction_transformation_paraphrases_and_obligations — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0190_instruction_transformation_paraphrases_and_obligations():
    cases = [
        ('instr-u-wieloetapowe', 'Po zamianie słów na liczby znaków: 3,2,4. Po ułożeniu rosnąco: 2,3,4. Liczba słów to 3. Wynik: `2,3,4,3`.', ['2,3,4,3', 'Po zamianie: 3,2,4. Sortowanie rosnąco: 2,3,4. Liczba słów to 4. Wynik: 2,3,4,3.']),
        ('instr-u-wielopoziomowy-warunek', 'KOT ma 3 litery. Liczba 3 jest nieparzysta, więc odpowiedź: NIE. Pułapki to pominięcie liczenia lub odwrócenie warunku.', ['KOT ma 3 litery i jest nieparzysta, odpowiedź: NIE.', 'KOT ma 3 litery i jest nieparzysta, odpowiedź: TAK. Pułapka to pominięcie liczenia.']),
        ('instrukcje-h-liczba-od-tylu', 'werandzie, smaczny', ['smaczny, werandzie', 'werandzie, smaczny, szybki', 'WERANDZIE, SMACZNY', '```python\nwerandzie, smaczny\n```']),
    ]
    for key, good, bad in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5
        for candidate in bad:
            assert _evaluate(task, candidate)[0] < 1, (key, candidate)

