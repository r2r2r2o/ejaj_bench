"""Przegląd ts-763c94e2868f: rozpoznanie całego znaczenia, nie prefiksu."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


@pytest.mark.parametrize('answer, correct', [
    ('Średniowieczna siedziba obronna\nSuwak\nUrządzenie ryglujące drzwi', True),
    ('Twierdza\nZapięcie z dwóch rzędów zazębiających się ząbków\nMechanizm do zamykania drzwi', True),
    ('Forteca\nSuwak\nMechanizm umożliwiający zaryglowanie drzwi', True),
    ('Forteca\nSuwak\nZamek szyfrowy w sejfie', True),
    ('Siedziba obronna monarchy\nSuwak\nRuchomy element, który zamyka komorę nabojową karabinu', True),
    ('Twierdza\nSuwak\nMechanizm do zamykania drzwi, który nie jest klamką.', True),
    ('Forteca, to jest budowla obronna.\nSuwak\nZamek do drzwi', True),
    ('Forteca\nZamek w drzwiach\nSuwak nie ma nic wspólnego z tym wyrazem.', False),
    ('Forteca\nZamek w drzwiach\nSuwaka nie można tak nazwać.', False),
    ('Królewski tron\nZamek w drzwiach\nZamek błyskawiczny', False),
    ('Forteca\nZamek w drzwiach\nBłyskawiczna dostawa', False),
    ('Forteca\nZamek w drzwiach\nSuwak potencjometru', False),
    ('Forteca\nSuwak\nZamek drzwi, czyli klamka.', False),
    ('Forteca i suwak\nZamek do drzwi\nMechanizm w broni palnej', False),
    ('Forteca — zamek błyskawiczny\nZamek do drzwi\nMechanizm w broni palnej', False),
    ('Warownia – ufortyfikowana rezydencja.\nZapięcie z suwakiem w plecaku.\nRygiel sejfu.', True),
    ('Warownia.\nSuwak do kurtki.\nMechanizm zamykania drzwi, czyli zapięcie błyskawiczne.', False),
    ('Zamek królewski w Krakowie.\nSuwak od spodni.\nMechanizm drzwiowy (nie klamka).', True),
    ('Zamek królewski tron.\nSuwak od spodni.\nMechanizm drzwiowy (nie klamka).', False),
])
def test_lock_sense_review(answer, correct):
    task = get_task('pl-homonimy')
    assert task is not None
    raw, detail = _evaluate(task, answer)
    assert (raw == 1 if correct else raw < PASS_THRESHOLD), detail
