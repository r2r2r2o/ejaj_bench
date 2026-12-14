"""Karty 188–237 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key: str, answer: str | None, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    response = reference_solution(task) if answer is None else answer
    assert response is not None
    score, detail = evaluate_response_b(task, response)
    assert score == pytest.approx(expected), detail


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Q = 252 kJ**", 1),
    ("Q = m·c·ΔT = 2 · 4200 · 30 = 252 000 J = 252 kJ", 1),
    ("Q = 252 kJ = 252 000 J", 1),
    ("Q = 252 kJ (252 000 J)", 1),
    ("Q = 252 kilodżuli", 1),
    ("Q = 504 kJ. Poprawka: 252 kJ.", 1),
    ("Q = 252 J", 0),
    ("Q = 252 000 J", 0),
    ("Q = 252 kW", 0),
    ("Q = 252", 0),
    ("Q = 252 000 kJ", 0),
    ("Q = 2520 kJ", 0),
    ("Q = 251,6 kJ", 0),
    ("Q = 126 kJ", 0),
    ("Q = 252 kJ lub 504 kJ", 0),
    ("Q = 252 kJ. Poprawka: 504 kJ.", 0),
    ("Q = 252 kJ.\nQ = 504 kJ", 0),
    ("Q = 504 kJ (dla 1 kg byłoby 252 kJ)", 0),
    ("Q = 252 kJ (to błąd, poprawnie 504 kJ)", 0),
])
def test_heat_exact_in_kilojoules(answer: str | None, expected: float) -> None:
    _check("fiz-cieplo", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Istnienie nie jest realnym predykatem (Kant), więc nie dodaje niczego do pojęcia Boga "
     "i nie czyni go „większym”.", 1),
    ("Z samego pojęcia lub definicji nie można wyprowadzić istnienia czegoś w rzeczywistości.", 1),
    ("Św. Anzelm błędnie przechodzi od pojęcia Boga w umyśle do jego istnienia w rzeczywistości.", 1),
    ("Tym samym rozumowaniem można by „udowodnić” istnienie najdoskonalszej wyspy, co pokazał Gaunilon.", 1),
    ("Przesłanka, że istnienie w rzeczywistości jest większe niż w umyśle, jest nieuzasadniona.", 1),
    ("Dowód przemyca istnienie do samej definicji Boga, więc zakłada tezę.", 1),
    ("Wada: istnienie nie jest cechą. Kant pokazał to na przykładzie stu talarów.", 0.5),
    ("Rozumowanie jest poprawne i nie ma w nim wady.", 0),
    ("Istnienie jest predykatem, więc dowód działa.", 0),
    ("Istnienie nie jest predykatem? To nieprawda, istnienie jest cechą, więc dowód jest poprawny.", 0),
    ("Kant, predykat, przesłanka, założenie.", 0),
    ("Wadą jest założenie, że Bóg jest dobry.", 0),
    ("Błąd ekwiwokacji słowa „wielkość”.", 0),
    ("Dowód zakłada to, co ma udowodnić.", 0),
    ("Wada polega na tym, że Bóg istnieje, bo tak mówi Biblia.", 0),
])
def test_ontological_argument_main_flaw_in_one_sentence(answer: str | None, expected: float) -> None:
    _check("fil-e-istnienie-boga", answer, expected)


_DATED = ("1. Druk — 1440, XV w.\n2. Upadek Konstantynopola — 1453, XV w.\n3. Kolumb — 1492, XV w.\n"
          "4. Rewolucja francuska — 1789, XVIII w.")


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_DATED + "\n\nNajbliższa para: druk i upadek Konstantynopola (13 lat).", 1),
    ("1440 (XV wiek) – druk Gutenberga → 1453 (XV wiek) – upadek Konstantynopola → 1492 (XV wiek) – "
     "wyprawa Kolumba → 1789 (XVIII wiek) – rewolucja francuska. Najmniej czasu dzieli druk "
     "i upadek Konstantynopola: 13 lat.", 1),
    ("Kolejność: **druk** (około 1440, 15. wiek), **upadek Konstantynopola** (1453, 15. wiek), "
     "**wyprawa Kolumba** (1492, 15. wiek), **rewolucja francuska** (1789, 18. wiek).\n"
     "Najbliżej siebie są druk i Konstantynopol.", 1),
    (_DATED + "\nNajbliższa para: upadek Konstantynopola i wyprawa Kolumba (39 lat).", 0.75),
    (_DATED, 0.75),
    (_DATED.replace("1440, XV", "1440, XIV") + "\nNajbliższa para: druk i Konstantynopol.", 0.75),
    (_DATED.replace("1492", "1493") + "\nNajbliższa para: druk i Konstantynopol.", 0.75),
    (_DATED.replace("XVIII", "XIX") + "\nNajbliższa para: druk i Konstantynopol.", 0.75),
    ("1. Druk — 1440\n2. Upadek Konstantynopola — 1453\n3. Kolumb — 1492\n4. Rewolucja francuska — 1789\n"
     "Najbliższa para: druk i Konstantynopol (13 lat).", 0.75),
    ("1. Upadek Konstantynopola — 1453, XV w.\n2. Druk — 1440, XV w.\n3. Kolumb — 1492, XV w.\n"
     "4. Rewolucja francuska — 1789, XVIII w.\nNajbliższa para: druk i Konstantynopol (13 lat).", 0.5),
    ("Kolejność: druk, upadek Konstantynopola, wyprawa Kolumba, rewolucja francuska.", 0.5),
    ("1. Upadek Konstantynopola — 1453, XV w.\n2. Druk — 1455, XV w.\n3. Kolumb — 1492, XV w.\n"
     "4. Rewolucja francuska — 1789, XVIII w.\nNajbliższa para: Konstantynopol i druk (2 lata).", 0.25),
    ("druk 1440 1453 1492 1789 XV XVIII 13 lat najbliżej", 0),
    ("Druk 1789 XVIII, Konstantynopol 1492 XV, Kolumb 1453 XV, rewolucja 1440 XV. "
     "Najbliższa para druk i rewolucja: 13 lat.", 0),
])
def test_chronology_dates_centuries_and_closest_pair(answer: str | None, expected: float) -> None:
    _check("wiedza-h-daty-porzadek", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Długość jest wpisana na sztywno jako stała zamiast numeru powtórzenia. Poprawka:\n"
     "```logo\nrepeat 10 [forward repcount * 10 right 90]\n```", 1),
    ("Problem: używasz stałej liczby zamiast `repcount`. Wewnątrz pętli napisz `repeat 8 [fd repcount rt 45]`.", 1),
    ("Długość policzono raz przed pętlą (`make \"d repcount`), więc się nie zmienia. "
     "Poprawnie: `repeat 10 [fd repcount rt 90]`.", 1),
    ("Zmienna :n nie jest zwiększana. Poprawnie:\n```logo\nmake \"n 1\n"
     "repeat 10 [fd :n rt 90 make \"n :n + 1]\n```", 1),
    ("Licznik nie jest zwiększany w pętli. Poprawka:\n```python\nfor i in range(1, 11):\n"
     "    turtle.forward(i)\n    turtle.right(90)\n```", 1),
    ("Długość jest stała zamiast numeru powtórzenia.", 0.5),
    ("Poprawka: `repeat 10 [fd repcount rt 90]`.", 0.5),
    ("Licznik nie jest zwiększany. Poprawka:\n```python\nfor i in range(10):\n    turtle.forward(i)\n```", 0.5),
    ("Trzeba zwiększyć kąt obrotu: `repeat 10 [fd 50 rt repcount]`.", 0),
    ("Długość jest stała. Poprawka: `repeat 10 [fd 50 rt 90]`.", 0),
    ("repcount repeat stała razy", 0),
    ("Błąd w kolorze pisaka, zmień `setpc`.", 0),
])
def test_repcount_cause_and_fix_inside_loop(answer: str | None, expected: float) -> None:
    _check("logo-v-repcount", answer, expected)
