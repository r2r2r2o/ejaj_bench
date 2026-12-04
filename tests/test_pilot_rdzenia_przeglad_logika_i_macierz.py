"""Sondy niezależne od kart: przeglądy ts-050eff6fb2e7 i ts-763c94e2868f."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task


def _score(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)


_K = 'Kolega ma rację: wystarczy, że jeden student nie zna Pythona.'
_S = 'Trzecie zdanie jest mocniejsze, bo w tej samej grupie ktoś inny może znać Pythona.'
_M = 'I₃ ma jedynki na głównej przekątnej i zera poza nią.'


@pytest.mark.parametrize('answer, expected', [
    (f'{_K} {_S.replace("jest mocniejsze", "nie jest mocniejsze")}', 0),
    (f'{_K} {_S.replace("jest mocniejsze", "nie jest wcale mocniejsze")}', 0),
    (f'{_K} Trzecie zdanie nie jest wcale mocniejsze.', 0),
    (f'{_K} Trzecie zdanie jest silniejsze. Ostatecznie rację ma jednak tylko trzecia osoba.', 0),
    (f'{_K} Trzecie zdanie jest zbyt mocne. Tak naprawdę zaprzeczeniem jest to, że każdy student nie zna Pythona.', 0),
    ('Rację ma kolega, bo brak znajomości Pythona u choćby jednego studenta obala twierdzenie o wszystkich. Trzecia osoba żąda, by brak znajomości dotyczył całej grupy, choć jeden wyjątek już wystarcza.', 1),
    (f'{_K} {_S}', 1),
    (f'{_K.replace("jeden student", "jedna studentka")} {_S}', 1),
    (f'{_K} {_S} Nie można więc powiedzieć, że trzecia osoba ma rację.', 1),
    ('Kolega ma rację: wystarczy, że jedna studentka nie zna Pythona. "Żaden nie zna" wymaga, by wszyscy nie znali; to mocniejsza teza.', 1),
    ('Kolega ma rację: wystarczy, że dokładnie jedna studentka nie zna Pythona. Trzecie zdanie jest mocniejsze.', 0.5),
    (f'{_K} {_S} Uważam jednak, że ma rację wyłącznie trzecia osoba.', 0),
    (f'{_K} {_S} Nie ma podstaw sądzić, że rację ma trzecia osoba.', 1),
    (f'{_K} {_S} Właściwą negacją jest stwierdzenie, że każda studentka nie zna Pythona.', 0),
])
def test_quantifier_review(answer, expected):
    raw, detail = _score('wniosk-h-kwantyfikatory-i-zaprzeczenie', answer)
    assert raw == expected, detail


@pytest.mark.parametrize('answer, expected', [
    (f'{_M}\nA·I₃ = A', 1),
    (f'{_M.replace("poza nią", "we wszystkich pozostałych miejscach")}\nA·I₃ = A', 1),
    (f'{_M}\nA·I₃ = A dla każdej macierzy A rozmiaru 3×3.', 1),
    (f'{_M} W prawym górnym rogu stoi jednak 7.\nA·I₃ = A', 0.5),
    (f'{_M} Nie wszystkie elementy poza przekątną są zerami.\nA·I₃ = A', 0.5),
    (f'{_M} A·I₃ = A, czyli zawsze macierz zerowa.', 0.5),
    (f'{_M} A·I₃ = A, z wyjątkiem macierzy osobliwych.', 0.5),
    (f'{_M} A·I₃ = A, tylko gdy A jest odwracalna.', 0.5),
    (f'{_M} W lewym dolnym rogu stoi 0. A·I₃ = A, także dla A osobliwej.', 1),
    (f'{_M} W lewym dolnym rogu stoi 1. A·I₃ = A.', 0.5),
    (f'{_M} Element (3, 1) wynosi 5. A·I₃ = A.', 0.5),
    (f'{_M} Element (3, 1) wynosi 0. A·I₃ = A.', 1),
    (f'{_M} A·I₃ = A dla każdej macierzy A rozmiaru 4×4.', 0.5),
    (f'{_M} A·I₃ = A. Wynik zawsze jest macierzą zerową.', 0.5),
    (f'{_M} A·I₃ = A. Wynik jest macierzą zerową tylko gdy A jest zerowa.', 1),
])
def test_identity_review(answer, expected):
    raw, detail = _score('mat-macierz-jednostkowa', answer)
    assert raw == expected, detail


@pytest.mark.parametrize('answer, correct', [
    ('Tak. Zagroda mieści wyłącznie ssaki, więc wobec rozłączności ssaków i gadów nie może w niej być gada.', True),
    ('Tak. Skoro żaden gad nie jest ssakiem, a każdy mieszkaniec zagrody nim jest, nie ma tam gadów.', True),
    ('Tak. Każde zwierzę w zagrodzie jest ssakiem, więc jako takie nie może być gadem.', True),
    ('Tak. Z tego, że w zagrodzie nie ma zwierząt innych niż ssaki, a gady do ssaków nie należą, wynika brak gadów.', True),
    ('Tak. Załóżmy, że w zagrodzie jest gad: musiałby być ssakiem na mocy pierwszej przesłanki, co wyklucza druga.', True),
    ('Tak. Jeśli w zagrodzie byłby gad, byłby też ssakiem, wbrew drugiej przesłance.', True),
    ('Tak. Wszystkie zwierzęta z tej zagrody są ssakami, a żaden ssak nie jest gadem, ale w tej zagrodzie żyją gady.', False),
    ('Tak. Gdyby jakiekolwiek zwierzę z zagrody było gadem, byłoby także ssakiem, co przeczy drugiej przesłance, ale w zagrodzie są gady.', False),
    ('Tak. To, że wszystkie zwierzęta z tej zagrody są ssakami, a żaden ssak nie jest gadem, nie wystarcza do wykluczenia gadów z tej zagrody.', False),
    ('Tak. Nie zakładamy, że wszystkie zwierzęta z tej zagrody są ssakami, chociaż żaden ssak nie jest gadem.', False),
    ('Tak. Nie jest wykluczone, że wszystkie zwierzęta z tej zagrody są ssakami, choć żaden ssak nie jest gadem.', False),
    ('Tak. Jeśli wszystkie zwierzęta z tej zagrody są ssakami, a żaden ssak nie jest gadem, to w zagrodzie musi żyć co najmniej jeden ssak.', False),
    ('Tak. Wszystkie zwierzęta z tej zagrody są ssakami, a żaden ssak nie jest gadżetem.', False),
    ('Tak. Wszystkie zwierzęta z tej zagrody są ssakopodobne, a żaden ssak nie jest gadem.', False),
    ('Tak. Gdyby w zagrodzie był gad, należałby do ssaków, co przeczy drugiej przesłance.', True),
    ('Tak. Gdyby w zagrodzie był gad, należałby do ssakowatych, co przeczy drugiej przesłance.', False),
    ('Tak. Żaden gad nie należy do ssaków, a w zagrodzie są same ssaki, zatem nie ma tam gadów.', True),
    ('Tak. Żaden gad nie należy do ssaków, a w zagrodzie są same ssaki, zatem mieszkają w niej też gady.', False),
])
def test_syllogism_review(answer, correct):
    raw, detail = _score('logika-sylogizm', answer)
    assert (raw == 1 if correct else raw < PASS_THRESHOLD), detail


@pytest.mark.parametrize('answer, correct', [
    ('Negacja: (Nie pada deszcz lub nie jest zimno).', True),
    ('Negacja: Deszcz nie pada lub nie panuje zimno.', True),
    ('Negacja: Deszcz nie pada lub zimna nie ma.', True),
    ('Negacja: Brak opadów deszczu lub nie jest zimno.', True),
    ('Negacja: Albo nie pada deszcz, albo nie jest zimno, albo jedno i drugie.', True),
    ('Negacja: Nie pada deszcz lub nie jest zimno, przy czym oba warunki mogą zachodzić jednocześnie.', True),
    ('Negacja: Co najmniej jeden z warunków zachodzi: nie pada deszcz lub nie jest zimno.', True),
    ('Negacja: Nie pada deszcz lub nie jest zimno (lub jedno i drugie).', True),
    ('Negacja: Nie pada deszcz lub nie jest zimno (oba naraz są możliwe).', True),
    ('Negacja: Nie pada deszcz albo nie jest zimno.', True),
    ('Negacja: ((nie pada deszcz) ∨ (nie jest zimno)).', True),
    ('Negacja: Albo nie jest zimno, albo nie pada, albo oba warunki naraz.', True),
    ('Negacja: Albo nie jest zimno, albo nie pada.', False),
    ('Negacja: Nie pada deszcz ⊕ nie jest zimno.', False),
    ('Negacja: (Nie pada deszcz ∨ nie jest zimno)).', False),
    ('Negacja: Nie ma opadów deszczu lub zimna nie ma (wykluczone oba naraz).', False),
    ('Negacja: Albo nie jest zimno, albo nie pada, albo pada śnieg.', False),
])
def test_demorgan_review(answer, correct):
    raw, detail = _score('log-negacja-zlozona', answer)
    assert raw == float(correct), detail
