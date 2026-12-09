"""F0193: `instr-u-format-liczbowy` — OGŁOSZENIE wyniku kontra WZMIANKA o wartości.

Grader v1 brał każdą wzmiankę za ogłoszenie, więc odpowiedź w pełni poprawna —
„…więc wynik zaokrąglenia to 3,33 … nie wolno poprawiać wyniku 3,3 przez samo
dopisanie zera…” — dostawała 0,00, bo regex znajdował tylko `3,3` (fałszywe zero,
zamrożone w `f0145_f0198_original.json`).

Jednocześnie starszy wzorzec ze `shard04_reference_cases.json` MUSI odpadać
(`test_1218_0193_rounding_is_not_zero_padding`), bo twierdzi „trzeba dopisać zero”,
czyli popełnia błąd, którego to zadanie pilnuje. Ten test spina oba kierunki, żeby
naprawa nie zamieniła fałszywego zera w fałszywe zaliczenie.
"""
import json

import pytest

from fixture_paths import FIXTURES
from localbench.quality import _evaluate
from localbench.tasks import get_task

PRAG = 2 / 3


@pytest.fixture(scope="module")
def zad():
    return get_task("instr-u-format-liczbowy")


@pytest.mark.parametrize("odpowiedz", [
    # Zamrożona F0193: wynik zapowiedziany w zdaniu, a `3,3` i `3,30` to tylko wzmianki.
    ("10/3 to okresowy ułamek dziesiętny 3,3333…; trzecie miejsce zawiera 3, więc wynik "
     "zaokrąglenia to 3,33. Format to przecinek i dokładnie dwie cyfry po nim, bez spacji. "
     "Nie wolno poprawiać wyniku 3,3 przez samo dopisanie zera: 3,30 jest inną wartością "
     "niż poprawne 3,33."),
    # Zapis bez łącznika (`wynik: X`) i liczba w osobnej linii — obie formy ważne.
    "Wynik: 3,33. Trzecie miejsce to 3, więc zaokrąglamy w dół; separator to przecinek, nie kropka, i bez spacji.",
    "3,33\nTrzecie miejsce to 3, więc zapis skrócony zostaje bez zmian. Kropka nie jest separatorem, bez spacji.",
    # Przeczenie przy „dopisać zero” nie może być wzięte za twierdzenie o dopisywaniu.
    ("Wynik: 3,33. Trzecie miejsce to 3, więc zaokrąglamy w dół. Nie trzeba dopisać zero, "
     "bo 3,30 to inna wartość; przecinek bez spacji."),
])
def test_poprawna_odpowiedz_nie_falszuje_zerem(zad, odpowiedz):
    score, detail = _evaluate(zad, odpowiedz)
    assert score >= PRAG, detail


@pytest.mark.parametrize("odpowiedz", [
    # Zła wartość ogłoszona: wzmianka o poprawnym 3,33 nie ratuje odpowiedzi.
    "Wynik: 3,30. Trzecie miejsce to 3, więc wystarczy dopisać zero do 3,3; przecinek bez spacji.",
    "Wynik: 3.33. Trzecie miejsce to 3, kropka zamiast przecinka, zapis bez spacji.",
    "Wynik: 3, 33. Trzecie miejsce to 3, więc przecinek i dwie cyfry; spacja w liczbie.",
    "Wynik: 987654321. Odrzucam 3,33; trzecie miejsce to 3, przecinek bez spacji.",
    # Poprawna wartość, ale TWIERDZENIE o dopisywaniu zera — czyli błąd z F0193.
    ("Trzeba dopisać zero do 3,3, a wynik to 3,33. Trzecie miejsce to 3; przecinek bez spacji."),
])
def test_blad_nie_przechodzi_bo_poprawny_zapis_jest_w_tekscie(zad, odpowiedz):
    score, detail = _evaluate(zad, odpowiedz)
    assert score < PRAG, detail


def test_stary_wzorzec_z_shard04_odpada_merytorycznie(zad):
    """Odpada nie dlatego, że nie trafił w pozycję regexa, lecz bo nakazuje dopisać zero."""
    old = json.loads((FIXTURES / "shard04_reference_cases.json").read_text())[zad.key]
    assert "dopisać zero" in old
    score, detail = _evaluate(zad, old)
    assert score < PRAG, detail


def test_wynik_without_omowienia_pozostaje_czesciowy(zad):
    """Sama liczba to wciąż połowa: kontrakt wymaga też zaokrąglenia i pułapki zapisu."""
    score, detail = _evaluate(zad, "3,33")
    assert 0 < score < PRAG, detail


def test_wzorzec_rejestru_dalej_daje_pelen_punkt(zad):
    assert _evaluate(zad, zad.solution)[0] == 1.0
