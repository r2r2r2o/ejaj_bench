import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.v3.reference import reference_solution


@pytest.mark.parametrize(('key', 'answer'), [
    ('mat-procent-odwrotny', 'Cena: 80 euro'),
    ('mat-procent-odwrotny', 'Cena: 80 zł. Po sprawdzeniu poprawna cena to jednak 76,80 zł.'),
    ('mat-procent-odwrotny', 'Cena: 80 zł. Cena: 79 zł.'),
    ('mat-procent-odwrotny', 'Cena: 80 zł lub 79 zł.'),
    ('mat-procent-odwrotny', 'Po podwyżce cena wynosi 80 zł.'),
    ('mat-procent-odwrotny', 'Cena: 80 zł po podwyżce.'),
    ('mat-wyznacznik-3x3', 'tr = -3'),
    ('mat-wyznacznik-3x3', 'det = -3; ostatecznie det = 3.'),
    ('mat-wyznacznik-3x3', 'det = -3/2. Obliczenia: -3.'),
    ('mat-wyznacznik-3x3', 'det = -3. Wynik: 3.'),
    ('mat-wyznacznik-3x3', 'det = -3 (wynik: 3).'),
    ('mat-vhard-1-mieszanie', 'Końcowo będzie 16 l. Dolać 10 l — poprawka: należy dolać 16 l.'),
    ('mat-vhard-1-mieszanie', 'Dolać 10 l. Dolać 16 l.'),
    ('mat-vhard-1-mieszanie', 'Dolać 10 l lub 16 l.'),
    ('mat-vhard-1-mieszanie', 'Nie należy dolać 10 l.'),
    ('mat-bitowe', '1) 45, 2) 101101, 3) 256'),
    ('mat-bitowe', '1) 45, 2) 101100, 3) 255'),
    ('mat-bitowe', '1) 45, 2) 101101, 3) 255; poprawka: 3) 256'),
    ('mat-bitowe', '1) 45₁₀, 2) 101101₈, 3) 255₁₀'),
    ('pl-idiom-2', '1-C, 2-A, 3-B, 2-B'),
    ('instr-3-slowa', 'Niebo nie niebieskie'),
    ('instr-3-slowa', '```\nNiebo jest niebieskie.\n```'),
    ('instr-3-slowa', 'Niebo niebieskie? Nigdy'),
    ('logika-blad-wnioskowania', 'Poprawne: afirmacja następnika; przeciwna opinia: niepoprawne.'),
    ('logika-blad-wnioskowania', 'Niepoprawne: nie afirmacja następnika, tylko modus ponens.'),
    ('logika-blad-wnioskowania', 'Niepoprawne: afirmacja następnika (poprawka: modus ponens).'),
])
def test_invalid_static_answer_cannot_pass(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score < PASS_THRESHOLD, detail


@pytest.mark.parametrize(('key', 'answer'), [
    ('mat-procent-odwrotny', 'Cena: 80,00 zł (96 zł to sześć równych części po 16 zł, a przed podwyżką było ich pięć).'),
    ('mat-procent-odwrotny', 'Cena: 80 zł. Po podwyżce cena wynosi 96 zł.'),
    ('mat-procent-odwrotny', 'Po podwyżce cena wynosi 96 zł, a cena przed podwyżką wynosiła 80 zł.'),
    ('mat-wyznacznik-3x3', 'det = −3. Po eliminacji przekątna to 1, −3, 1.'),
    ('mat-wyznacznik-3x3', 'det = -3 (2 + 4 − 9).'),
    ('mat-vhard-1-mieszanie', 'Dolać należy 10,0 l: z równania 15% · (6 + w) = 40% · 6 wynika w = 10.'),
    ('mat-vhard-1-mieszanie', 'Trzeba dolać 10 litrów wody.'),
    ('mat-vhard-1-mieszanie', 'Nie należy dolać 16 l; należy dolać 10 l.'),
    ('mat-bitowe', '1) 45, 2) 0101101, 3) 255'),
    ('mat-bitowe', '1) 45, 2) 101101₂, 3) 255'),
    ('mat-bitowe', '1) 45₁₀, 2) 101101₂, 3) 255₁₀'),
    ('pl-idiom-2', '1-C,2-A,3-B'),
    ('instr-3-slowa', 'Niebo jest błękitne'),
    ('instr-3-slowa', 'Niebo jest jasnoniebieskie'),
    ('logika-blad-wnioskowania', 'Niepoprawne: potwierdzenie następnika (ulice mogła zmoczyć polewaczka).'),
    ('logika-blad-wnioskowania', 'Niepoprawne: afirmacja następnika (a nie modus ponens).'),
])
def test_valid_reference_and_equivalent_static_answer_earn_full_credit(key, answer):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _evaluate(task, reference)[0] == 1.0
    score, detail = _evaluate(task, answer)
    assert score == 1.0, detail
