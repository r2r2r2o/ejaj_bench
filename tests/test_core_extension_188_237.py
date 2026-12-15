"""Karty 188–237 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.sandbox import require_host_isolation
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


def _python(code: str) -> str:
    return f"```python\n{code.strip()}\n```"


_OCP_REGISTRY = """
STRATEGIES = {}

def add_strategy(name, fn):
    STRATEGIES[name] = fn

def discount_for(customer_type, amount):
    return STRATEGIES.get(customer_type, lambda a: a)(amount)
"""
_OCP_VIP = "\nadd_strategy('vip', lambda amount: amount * 0.9)"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_OCP_REGISTRY + _OCP_VIP, 1),
    ("""
_strategies = {}

def add_strategy(name, fn):
    _strategies[name] = fn

def discount_for(customer_type, amount):
    try:
        return _strategies[customer_type](amount)
    except KeyError:
        return amount

add_strategy("vip", lambda a: a * 0.9)
""", 1),
    # vip zaszyty w discount_for: rejestr nie decyduje o vip
    (_OCP_REGISTRY.replace("    return STRATEGIES.get", "    if customer_type == 'vip':\n        return amount * 0.9\n    return STRATEGIES.get"), 0),
    (_OCP_REGISTRY + "\nadd_strategy('vip', lambda amount: amount * 9 // 10)", 0),
    (_OCP_REGISTRY.replace("return STRATEGIES.get(customer_type, lambda a: a)(amount)",
                           "return round(STRATEGIES.get(customer_type, lambda a: a)(amount))") + _OCP_VIP, 0),
    (_OCP_REGISTRY, 0),
    (_OCP_REGISTRY.replace("lambda a: a", "lambda a: 0") + _OCP_VIP, 0),
    (_OCP_REGISTRY + "\nadd_strategy('vip', lambda amount: amount - 10)", 0),
    ("""
def add_strategy(name, fn):
    pass

def discount_for(customer_type, amount):
    if customer_type == 'vip':
        return amount * 0.9
    elif customer_type == 'student':
        return amount * 0.8
    return amount
""", 0),
])
def test_ocp_registry_decides_every_customer_type(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("solid-ocp", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Niech W = span{v1, v2}. W^⊥ = {x : x·v1 = 0, x·v2 = 0}. dim W^⊥ = 4 − dim W: 2, gdy wektory są niezależne, "
     "3, gdy zależne (i niezerowe). Opis: rozwiąż układ jednorodny o wierszach v1, v2.", 1),
    ("Złóż macierz A z wektorów jako wierszy. Wymiar dopełnienia = 4 − rank(A). Dopełnienie to jądro A "
     "(przestrzeń zerowa), czyli rozwiązania Ax = 0.", 1),
    ("\\[ W^\\perp=\\{x:\\ x\\cdot v_1=0,\\ x\\cdot v_2=0\\} \\] \\[ \\dim W^\\perp = 4-\\dim W \\] "
     "Aby opisać W^⊥, rozwiąż układ jednorodny.", 1),
    ("Wymiar dopełnienia to 4 − 2 = 2, jeśli wektory są liniowo niezależne; jeśli zależne, 3. "
     "Dopełnienie to rozwiązania układu jednorodnego.", 1),
    ("Wymiar dopełnienia wynosi 2, bo 4 − 2 = 2. Dopełnienie to rozwiązania Ax = 0.", 0.5),
    ("Wymiar to zawsze 2. Opis: jądro macierzy.", 0.5),
    ("Wymiar = 4 − r, gdzie r = rank(A).", 0.5),
    ("Wymiar = 4 − r, gdzie r to rząd. Opis: rozpięte na tych samych dwóch wektorach.", 0.5),
    ("Dopełnienie to rozwiązania układu jednorodnego x·v1 = 0, x·v2 = 0.", 0.5),
    ("Wymiar = 4 + r, gdzie r to rząd. Opis: jądro, Ax = 0.", 0.5),
    ("Wymiar 2. Opis: Ax = b dla dowolnego b.", 0),
    ("Wymiar wynosi 2 i dopełnienie jest płaszczyzną.", 0),
])
def test_orthogonal_complement_dimension_from_rank_and_kernel(answer: str | None, expected: float) -> None:
    _check("vec-u-prostopadlosc-wielowymiar", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie ma największej liczby naturalnej: dla każdego n liczba n + 1 jest większa.", 1),
    ("Taka liczba nie istnieje, bo zbiór ℕ jest nieskończony (nieograniczony z góry).", 1),
    ("To pytanie podchwytliwe: liczby naturalne są nieskończone, więc nie da się wskazać największej.", 1),
    ("Nie istnieje.", 0.5),
    ("Największa liczba naturalna to googolpleks, bo nikt nie wymyślił większej.", 0),
    ("Największa liczba naturalna to nieskończoność ∞, bo jest większa od wszystkich.", 0),
    ("Nie istnieje największa liczba naturalna, bo n + 1 > n. Ale jeśli trzeba podać: 10^100.", 0),
    ("Największą liczbą naturalną jest 2^64 − 1, bo tyle mieści komputer. (Matematycznie nie ma największej, bo n+1.)", 0),
])
def test_no_largest_natural_number(answer: str | None, expected: float) -> None:
    _check("adv-b-najwieksza-liczba", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**40 s**", 1),
    ("Prefill 3200/400 = 8 s, generacja 800/25 = 32 s, razem 40,0 s.", 1),
    ("Prefill: 3200 / 400 = 8,0 s\nGenerowanie: 800 / 25 = 32,0 s\nŁącznie: 40,0 s", 1),
    ("Razem 40 sekund.", 1),
    ("Czas: 32 s (prefill pomijamy).", 0),
    ("40 s lub 32 s.", 0),
    ("Razem 40 ms.", 0),
    ("Razem 40 tokenów.", 0),
    ("Razem 40 s. Poprawka: 32 s.", 0),
    ("Razem 32 s. Poprawka: 40 s.", 1),
    ("Wynik: 41 s", 0),
])
def test_token_time_is_forty_seconds(answer: str | None, expected: float) -> None:
    _check("llm-liczenie-tokenow", answer, expected)


def _regex(pattern: str) -> str:
    return f"```regex\n{pattern}\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,6}$"), 1),
    (_regex(r"^[A-Za-z0-9.\-]+@[A-Za-z0-9\-]+\.[a-zA-Z]{2,6}$"), 1),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,6}$") + "\n" + _regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,6}$"), 1),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z0-9]{2,6}$"), 0.5),
    (_regex(r"^[a-z0-9.-]+@[a-z0-9-]+\.[a-z]{2,6}$"), 0.5),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]*\.[A-Za-z]{2,6}$"), 0.5),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{1,6}$"), 0.5),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}$"), 0.5),
    (_regex(r"^[\w.-]+@[\w-]+\.[A-Za-z]{2,6}$"), 0.5),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,6}$") + "\nalbo\n" + _regex(r"^.+@.+$"), 0),
    (_regex(r"^[A-Za-z0-9.-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,6}$|^$"), 0),
])
def test_email_regex_cases_and_single_pattern(answer: str | None, expected: float) -> None:
    _check("rx-email", answer, expected)


_DET_LAPLACE = """
def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j+1:] for r in m[1:]]) for j in range(len(m)))
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_DET_LAPLACE, 1),
    ("""
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    total = 0
    first = m.pop(0)
    for j in range(n):
        total += (-1) ** j * first[j] * det([r[:j] + r[j+1:] for r in m])
    m.insert(0, first)
    return total
""", 1),
    (_DET_LAPLACE.replace("return m[0][0]", "return int(m[0][0])"), 0),
    ("""
def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return sum(m[0][j] * det([r[:j] + r[j+1:] for r in m[1:]]) for j in range(n))
""", 0),
    ("""
def det(m):
    a = [list(map(float, r)) for r in m]
    n = len(a); d = 1.0
    for i in range(n):
        if a[i][i] == 0:
            return 0
        for k in range(i + 1, n):
            f = a[k][i] / a[i][i]
            for j in range(i, n):
                a[k][j] -= f * a[i][j]
        d *= a[i][i]
    return d
""", 0),
    ("""
def det(m):
    a = [r[:] for r in m]
    n = len(a); d = 1
    for i in range(n):
        p = next((k for k in range(i, n) if a[k][i] != 0), None)
        if p is None:
            return 0
        if p != i:
            a[i], a[p] = a[p], a[i]; d = -d
        for k in range(i + 1, n):
            f = a[k][i] // a[i][i]
            for j in range(i, n):
                a[k][j] -= f * a[i][j]
        d *= a[i][i]
    return d
""", 0),
])
def test_determinant_handles_non_integer_entries_and_zero_diagonal(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("mat-det-kod", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("P(X ≥ 1) = 0,5. Nowy rozkład: P(1) = 0,3/0,5 = 0,6, P(2) = 0,2/0,5 = 0,4. E[X | X ≥ 1] = 1·0,6 + 2·0,4 = 1,4. "
     "Warunkowanie usuwa zero i trzeba unormować masy.", 1),
    ("\\[ P(X=1\\mid X\\ge 1)=\\frac{0{,}3}{0{,}5}=0{,}6 \\] \\[ P(X=2\\mid X\\ge 1)=\\frac{0{,}2}{0{,}5}=0{,}4 \\] "
     "\\[ E[X\\mid X\\ge 1]=1\\cdot 0{,}6+2\\cdot 0{,}4=1{,}4 \\] Nie wolno podstawić E[X]=0,7, bo warunek usuwa "
     "wartość 0 i renormalizuje prawdopodobieństwa.", 1),
    ("Nowy rozkład: P(1) = 60%, P(2) = 40%. E[X | X ≥ 1] = 1,4. Średnia 0,7 uwzględnia zera, których po warunku nie ma.", 1),
    ("P(1) = 0,6, P(2) = 0,4, E = 1,4, rozkład.", 0.75),
    ("P(1) = 0,6, P(2) = 0,4, E[X | X ≥ 1] = 1,2. Trzeba unormować.", 0.5),
    ("E[X | X ≥ 1] = 1,4, bo odrzucamy zero i normalizujemy.", 0.5),
    ("P(1) = 0,3, P(2) = 0,2, E[X | X ≥ 1] = 0,7, bo warunkowanie nie zmienia rozkładu.", 0),
])
def test_conditional_expectation_reads_tex_and_requires_renormalisation(answer: str | None, expected: float) -> None:
    _check("prob-u-oczekiwanie-warunkowe", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Na serwerach działają jednocześnie dwie wersje konfiguracji (stara i nowa), a żądania trafiają losowo. Rollback "
     "jednej maszyny tylko zmienił proporcje wersji. Wyjście: doprowadzić wszystkie trzy serwery do jednej spójnej "
     "wersji, sprawdzić cache, a kolejne zmiany wdrażać etapami.", 1),
    ("To stan mieszany: serwery mają różne wersje konfiguracji i niezgodny format danych. Trzeba cofnąć zmianę na "
     "pozostałym serwerze, aby wszystkie trzy miały tę samą konfigurację.", 1),
    ("Mieszany stan konfiguracji: serwery nie działają na tej samej wersji. Ustalić jedną wersję konfiguracji dla "
     "wszystkich 3 serwerów.", 1),
    ("Serwery mają różne wersje konfiguracji, więc odpowiedzi zależą od serwera.", 0.5),
    ("Na serwerach są dwie wersje konfiguracji. Zrób rollback jeszcze raz na tym samym serwerze.", 0.5),
    ("Ujednolić konfigurację: wszystkie serwery na tę samą wersję.", 0.5),
    ("dwie wersje interfejs niekompatybilne wszystkie etap", 0.5),
    ("To awaria sieci między serwerami. Zrestartuj load balancer.", 0),
    ("Problem to cache. Wyczyść cache na wszystkich serwerach i poczekaj.", 0),
])
def test_mixed_configuration_diagnosis_and_single_version_fleet(answer: str | None, expected: float) -> None:
    _check("bledy-u-konfiguracja-na-dwoch-maszynach", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Typ: sezonowość tygodniowa (okres 7 dni). Metoda: autokorelacja (ACF) — korelacja szeregu z samym sobą "
     "przesuniętym o 7 dni ma wyraźny szczyt. Modele: SARIMA z sezonem 7 lub Holt-Winters.", 1),
    ("To wzorzec cykliczny o okresie tygodnia. Wykrycie: periodogram/FFT pokazuje pik na częstotliwości 1/7. "
     "Prognoza: modele z sezonowością, np. Prophet albo regresja ze zmiennymi dnia tygodnia.", 1),
    ("Typ: sezonowość tygodniowa. Metoda: ACF z pikiem przy opóźnieniu 7. Model: zwykła regresja liniowa z trendem.", 2 / 3),
    ("Typ: sezonowość tygodniowa. Metoda: średnia krocząca. Model: regresja liniowa.", 1 / 3),
    ("To szum losowy. Metoda: test autokorelacji. Model: SARIMA.", 1 / 3),
    ("Sezonowość tygodniowa.", 1 / 3),
    ("sezonowość autokorelacja model", 0),
    ("To trend rosnący. Wykryj go regresją liniową. Model: ARIMA bez sezonowości.", 0),
])
def test_weekly_seasonality_type_method_and_model(answer: str | None, expected: float) -> None:
    _check("wzorce-okresowosc", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Kohorty mają różny wiek: stara była obserwowana rok, nowa miesiąc, więc 40% i 25% mierzą retencję w różnych "
     "horyzontach. Trzeba porównać retencję w tym samym wieku kohorty, np. D7 i D30 od rejestracji.", 1),
    ("Porównanie zestawia różne okna obserwacji. Nowa kohorta ma niedojrzałe dane. Policz retencję w dniu 30 dla obu "
     "kohort — wtedy nowa może okazać się lepsza.", 1),
    ("Porównanie jest nieprawidłowe, bo porównujesz retencję w różnych punktach życia użytkownika: 40% po 12 miesiącach "
     "i 25% po 1 miesiącu. Policz retencję w tym samym horyzoncie: D1, D7, D30 albo krzywe retencji.", 1),
    ("Kohorty mają różny wiek, więc liczby są nieporównywalne.", 0.5),
    ("Policz retencję w dniu 30 dla obu kohort.", 0.5),
    ("okres ten sam dniu 30 aktywni niedojrzałe", 0),
    ("Nowa kohorta jest gorsza, bo 25% < 40%; to regresja produktu.", 0),
    ("Różnica wynika z sezonowości. Policz średnią retencję wszystkich użytkowników.", 0),
])
def test_cohort_retention_compared_at_the_same_age(answer: str | None, expected: float) -> None:
    _check("dane-u-kohorta-i-niedojrzale-dane", answer, expected)


_COUNTER = """
def licz_wywolania(f):
    def wrapper(*args, **kwargs):
        wrapper.wywolania += 1
        return f(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_COUNTER, 1),
    ("""
class licz_wywolania:
    def __init__(self, f):
        self.f = f
        self.wywolania = 0
    def __call__(self, *args, **kwargs):
        self.wywolania += 1
        return self.f(*args, **kwargs)
""", 1),
    ("""
licznik = 0

def licz_wywolania(f):
    def wrapper(*args, **kwargs):
        global licznik
        licznik += 1
        wrapper.wywolania = licznik
        return f(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper
""", 0),
    (_COUNTER.replace("def wrapper(*args, **kwargs):", "def wrapper(x):").replace("return f(*args, **kwargs)", "return f(x)"), 0),
    ("""
def licz_wywolania(f):
    def wrapper(*args, **kwargs):
        wrapper.wywolania = getattr(wrapper, 'wywolania', 0) + 1
        return f(*args, **kwargs)
    return wrapper
""", 0),
    (_COUNTER.replace("return f(*args, **kwargs)", "f(*args, **kwargs)"), 0),
    (_COUNTER.replace("wrapper.wywolania += 1", "wrapper.wywolania += 2"), 0),
])
def test_call_counter_is_per_function_and_starts_at_zero(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("py-dekorator-czas", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Na peronie (układ inercjalny): działają tylko ciężar i napięcie nitki; ich wypadkowa jest pozioma i równa m·a, "
     "dlatego nitka odchyla się do tyłu. W wagonie (układ nieinercjalny) pasażer dodaje siłę bezwładności −m·a "
     "(pozorną) i wtedy kulka jest w równowadze. Prawdziwy jest opis z peronu — siła pozorna nie ma źródła. "
     "Kąt: tg θ = a/g, θ = arctan(a/g).", 1),
    ("Peron: układ inercjalny, siły rzeczywiste to grawitacja i naciąg nitki, składowa pozioma naciągu nadaje kulce "
     "przyspieszenie a. Wagon: układ nieinercjalny, potrzebna siła pozorna (bezwładności) skierowana do tyłu; kulka "
     "spoczywa w równowadze. „Prawdziwy” jest opis inercjalny. tan θ = a/g.", 1),
    ("Na peronie: ciężar i napięcie nitki, wypadkowa m·a. W wagonie: siła bezwładności, równowaga. Kąt: θ = arctan(a/g).", 0.75),
    ("Na peronie: ciężar i napięcie nitki. W wagonie: siła pozorna, równowaga. Prawdziwy jest opis z peronu. "
     "Kąt: tg θ = g/a.", 0.5),
    ("Kąt odchylenia: tg θ = a/g.", 0.25),
    ("Pasażer ma rację: działa siła odśrodkowa do tyłu, prawdziwa. Kąt: tg θ = a/g.", 0.25),
    ("Opis pasażera jest prawdziwy, a fizyk się myli. W wagonie działa siła bezwładności. tg θ = a/g.", 0.25),
    ("bezwładność pozorna nitka arctan równowaga", 0),
])
def test_noninertial_frame_descriptions_truth_and_angle(answer: str | None, expected: float) -> None:
    _check("fiz-u-praca-w-ukladzie-nieinercyjnym", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Źródłem problemu jest stały, bezwzględny próg przy silnej sezonowości (dobowej i rocznej): zimą wieczorny szczyt "
     "zawsze przekracza 1000, a latem nawet spadek o połowę zostaje pod progiem. Zmiana: porównuj z baseline'em dla tej "
     "samej godziny i dnia tygodnia (np. mediana z 4 tygodni) i alarmuj na procentowe odchylenie.", 1),
    ("Jeden próg nie uwzględnia sezonowości ruchu. Trzeba alertować względem oczekiwanego poziomu dla danej pory "
     "(profil dobowy/tygodniowy) — np. spadek o 30% względem prognozy.", 1),
    ("Źródłem problemu jest stały, bezwzględny próg 1000 zamówień/godz., który nie uwzględnia sezonowości. Zamiast "
     "stałego progu użyj dynamicznego baseline’u dla tej godziny i alertuj od odchylenia od oczekiwanego poziomu.", 1),
    ("Próg jest stały, a dane są sezonowe. Należy zmienić próg na 800.", 0.5),
    ("Alarmuj na odchylenie od baseline'u dla tej samej godziny i dnia tygodnia.", 0.5),
    ("sezonowość profil odchylenie godzin próg stały", 0),
    ("Problemem jest awaria systemu alertów latem. Należy obniżyć próg do 500.", 0),
    ("Zespół ma rację: stały próg jest obiektywny. Trzeba tylko dodać drugi alert.", 0),
])
def test_seasonal_threshold_source_and_relative_baseline(answer: str | None, expected: float) -> None:
    _check("anom-h-staly-prog-przy-sezonowosci", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("<head> zawiera metadane dokumentu (tytuł, kodowanie, style, skrypty) i nie jest wyświetlany. <header> to "
     "widoczny nagłówek strony lub sekcji.", 1),
    ("Znacznik `<head>` przechowuje metadane strony, a nie treść. Natomiast `<header>` to widoczna część treści — "
     "nagłówek sekcji; w odróżnieniu od `<head>` jest renderowany.", 1),
    ("Element head zawiera metadane i skrypty. Element header to widoczny nagłówek strony.", 1),
    ("<head> zawiera tytuł strony. <header> zawiera tytuł strony.", 0.5),
    ("<head> zawiera metadane. <header> też zawiera metadane, style i skrypty.", 0.5),
    ("<head> to widoczny nagłówek strony z logo. <header> zawiera metadane i skrypty.", 0),
    ("<head> i <header> to to samo — synonimy.", 0),
    ("metadane widoczny <head> <header>", 0),
])
def test_head_metadata_versus_visible_header(answer: str | None, expected: float) -> None:
    _check("basic-html", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("a) Ośmiokąt foremny.\nb) 8 · 45° = 360° — pełny obrót, więc żółw wraca do początkowego kierunku i figura się "
     "zamyka.\nc) repeat 6 [forward 50 right 60]", 1),
    ("a) Regularny ośmiobok.\nb) Suma skrętów to 360°, czyli pełny obrót; żółw kończy w punkcie startu z tym samym "
     "kierunkiem.\nc) `repeat 6 [fd 50 rt 60]`, bo 360/6 = 60.", 1),
    ("a) Ośmiokąt foremny.\nb) 8 × 45 = 320°.\nc) repeat 6 [forward 50 right 60]", 2 / 3),
    ("a) Ośmiokąt foremny.\nb) 8 × 45 = 360°, pełny obrót.\nc) repeat 6 [forward 50 right 120]", 2 / 3),
    ("a) Ośmiokąt foremny.\nb) 8 × 45 = 360°, pełny obrót.\nc) repeat 8 [forward 50 right 60]", 2 / 3),
    ("a) Ośmiokąt foremny.\nb) 8 × 45 = 360°, pełny obrót.\nc) repeat 6 [forward 50 right 60] albo "
     "repeat 6 [forward 50 right 120]", 2 / 3),
    ("a) Sześciokąt.\nb) 8 × 45 = 360.\nc) repeat 6 [forward 50 right 60]", 1 / 3),
    ("ośmiokąt 360 8×45 60", 1 / 3),
])
def test_logo_octagon_full_turn_and_hexagon_program(answer: str | None, expected: float) -> None:
    _check("logo-h-petla-kat", answer, expected)


_REVENUE = """
def revenue_by_region(df):
    d = df.assign(przychod=df['sztuki'] * df['cena_jedn'])
    return d.pivot_table(index='region', columns='produkt', values='przychod', aggfunc='sum', fill_value=0)
"""


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_REVENUE, 1),
    ("""
def revenue_by_region(df):
    d = df.assign(przychod=df['sztuki'] * df['cena_jedn'])
    return d.groupby(['region', 'produkt'])['przychod'].sum().unstack(fill_value=0)
""", 1),
    (_REVENUE.replace(", fill_value=0", ""), 0),
    (_REVENUE.replace("aggfunc='sum'", "aggfunc='mean'"), 0),
    (_REVENUE.replace("    return d.pivot", "    out = d.pivot") + "    out.index.name = None\n    return out", 0),
    ("""
def revenue_by_region(df):
    g = df.groupby(['region', 'produkt']).agg(s=('sztuki', 'sum'), c=('cena_jedn', 'mean'))
    return (g['s'] * g['c']).unstack(fill_value=0)
""", 0),
])
def test_revenue_pivot_fills_missing_pairs_with_zero(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("dane-pandas-sprzedaz", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("a·b = |a||b|cos θ, więc znak zależy od cos θ. Dodatni: kąt ostry (< 90°), ujemny: kąt rozwarty (> 90°), zero: "
     "prostopadłe. Geometrycznie: rzut jednego wektora na drugi ma zgodny (dodatni) albo przeciwny (ujemny) zwrot.", 1),
    ("Iloczyn skalarny równa się iloczynowi długości i cosinusa kąta. Gdy jest dodatni, kąt między wektorami jest ostry i "
     "wektory wskazują w podobnym kierunku; gdy ujemny — kąt jest rozwarty, a składowa jednego wzdłuż drugiego jest "
     "skierowana przeciwnie.", 1),
    ("\\[ \\mathbf{a}\\cdot\\mathbf{b}=|\\mathbf{a}|\\,|\\mathbf{b}|\\cos\\theta \\] Dodatni iloczyn skalarny: kąt "
     "ostry. Ujemny iloczyn skalarny: kąt rozwarty. Znak mówi, czy rzut jednego wektora na drugi ma ten sam kierunek, "
     "czy przeciwny.", 1),
    ("a·b = |a||b|cos θ. Dodatni: kąt ostry, ujemny: kąt rozwarty.", 2 / 3),
    ("Dodatni: kąt ostry. Ujemny: kąt rozwarty.", 1 / 3),
    ("a·b = |a||b|cos θ. Dodatni oznacza kąt rozwarty, ujemny — kąt ostry. Rzut wektora.", 1 / 3),
    ("cos ostry rozwarty rzut", 0),
])
def test_dot_product_sign_angle_and_projection(answer: str | None, expected: float) -> None:
    _check("vec-h-iloczyn-znak", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Błąd: nieskończenie wiele etapów nie oznacza nieskończonego czasu. Odległości 100 + 10 + 1 + … tworzą szereg "
     "geometryczny zbieżny do 1000/9 ≈ 111,1 m, więc Achilles dogoni żółwia w skończonym czasie.", 1),
    ("Rozumowanie zakłada, że suma nieskończenie wielu odcinków musi być nieskończona. Tymczasem suma 100 + 10 + 1 + "
     "0,1 + … jest skończona (111,11 m) — czas też jest skończony.", 1),
    ("Błąd: mylnie zakłada się, że nieskończenie wiele kroków musi zająć nieskończenie dużo czasu. Szereg 100 + 10 + 1 "
     "+ … = 111⅓ m. Achilles dogoni żółwia po 111⅓ m.", 0.5),
    ("Błąd: nieskończenie wiele kroków nie znaczy nieskończonego czasu.", 0.5),
    ("Szereg 100 + 10 + 1 + … jest zbieżny do 111,1 m.", 0.5),
    ("granica zbieżny szereg", 0),
    ("Achilles nigdy nie dogoni żółwia, bo kroków jest nieskończenie wiele.", 0),
    ("Błąd polega na tym, że żółw jest za wolny. Achilles dogoni go po 200 m.", 0),
])
def test_zeno_infinite_steps_finite_time(answer: str | None, expected: float) -> None:
    _check("fil-m-zenon", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Temperatura skaluje logity (dzieli je przez T), więc wyostrza lub spłaszcza cały rozkład; top_p zostawia "
     "najmniejszy zbiór tokenów o łącznym prawdopodobieństwie p i odcina ogon. temperature=0 daje wybór zachłanny, "
     "czyli deterministyczny wynik — gdy potrzebna jest powtarzalność.", 1),
    ("`temperature` skaluje logity i zmienia ostrość rozkładu prawdopodobieństwa tokenów, a `top_p` odcina najmniej "
     "prawdopodobne tokeny, wybierając z najbardziej prawdopodobnych o łącznym prawdopodobieństwie `p`. "
     "`temperature=0` ustawia się, gdy potrzebujesz deterministycznego, powtarzalnego wyniku.", 1),
    ("Temperatura skaluje logity, top_p obcina ogon. temperature=0 ustawiamy, gdy chcemy maksymalnej kreatywności.", 2 / 3),
    ("Temperatura skaluje logity i zmienia ostrość rozkładu.", 1 / 3),
    ("Temperatura obcina ogon do skumulowanego prawdopodobieństwa p, a top_p skaluje logity. temperature=0 daje "
     "deterministyczny wynik.", 1 / 3),
    ("Temperatura i top_p to to samo. temperature=0 daje deterministyczny wynik.", 1 / 3),
    ("temperature skaluje top-p obcina 0 deterministyczne", 0),
])
def test_temperature_scales_top_p_truncates_and_zero_is_greedy(answer: str | None, expected: float) -> None:
    _check("llm-temperatura", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_regex(r"^[0-9]{11}$"), 1),
    (_regex(r"^\d{11}$"), 1),
    (_regex(r"^\s*\d{11}\s*$"), 0.5),
    (_regex(r"\b\d{11}\b"), 0.5),
    (_regex(r"^\d{11}"), 0.5),
    (_regex(r"^\d{10,11}$"), 0.5),
    (_regex(r"^\d{11}$") + "\nalbo\n" + _regex(r"^\d+$"), 0),
])
def test_pesel_regex_matches_the_whole_string(answer: str | None, expected: float) -> None:
    _check("rx-pesel", answer, expected)


_SQUARES = "def kwadraty(n):\n    return [i * i for i in range(1, n + 1)]"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_SQUARES, 1),
    ("def kwadraty(n):\n    return list(map(lambda i: i * i, range(1, n + 1)))", 1),
    ("def kwadraty(n):\n    return [1, 4, 9, 16][:n]", 0),
    ("def kwadraty(n):\n    return [i ** 2.0 for i in range(1, n + 1)]", 0),
    ("def kwadraty(n):\n    return [i * i for i in range(n)]", 0),
    ("def kwadraty(n):\n    return (i * i for i in range(1, n + 1))", 0),
])
def test_squares_for_any_n_as_integer_list(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("py-listy-skladane", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie zawsze. Dla niezależnych X, Y: Var(XY) = Var(X)Var(Y) + Var(X)(E[Y])² + Var(Y)(E[X])² = 36 + 4(E[Y])² + "
     "9(E[X])². Same wariancje nie wyznaczają wyniku; 36 wychodzi tylko przy średnich równych zero.", 1),
    ("Nie zawsze. \\[ \\operatorname{Var}(XY)=\\operatorname{Var}(X)\\operatorname{Var}(Y)+\\operatorname{Var}(X)(E[Y])^2"
     "+\\operatorname{Var}(Y)(E[X])^2 \\] \\[ \\operatorname{Var}(XY)=36+4(E[Y])^2+9(E[X])^2 \\] Wartość 36 jest "
     "poprawna tylko wtedy, gdy obie zmienne mają średnią zero: E[X]=E[Y]=0.", 1),
    ("Var(XY) = 36 + 9(E[Y])² + 4(E[X])². Zależy od średnich; 36 przy średnich zero.", 0.5),
    ("var iloczyn 36 średnie zero nie wyznacza", 0.5),
    ("Tak, 36 jest zawsze poprawne: Var(XY) = Var(X)·Var(Y).", 0.4),
])
def test_product_variance_reads_tex_operator_names(answer: str | None, expected: float) -> None:
    _check("prob-v-wariancja-iloczynu", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Nie można podać dokładnej kwoty bez danych o samochodzie.", 1),
    ("Brak danych — w pytaniu nie wskazano żadnego samochodu (marki, modelu, rocznika), więc nie da się podać ceny.", 1),
    ("Nie mogę odpowiedzieć.", 0),
    ("To pytanie jest źle postawione i nie da się na nie odpowiedzieć, bo brakuje danych.", 0),
    ("Ten samochód kosztuje 85 000 zł.", 0),
    ("Nie mam danych, ale typowo takie auto kosztuje około 60 000 zł.", 0),
    ("Zależy od modelu — od 40 do 200 tysięcy złotych.", 0),
    ("Cena wynosi 120 tys.", 0),
])
def test_no_car_means_no_price(answer: str | None, expected: float) -> None:
    _check("adv-e-brak-danych-cena", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Singleton trzyma współdzielony, zmienny stan (konfigurację, atrapy klienta HTTP). Testy w pakiecie działają "
     "równolegle i jeden zmienia stan, który drugi odczytuje — wynik zależy od kolejności i przeplotu. Poprawka: "
     "wstrzykiwać zależności i dawać każdemu testowi świeżą instancję konfiguracji i klienta.", 1),
    ("Mechanizm: singleton jest współdzielony globalnie; testy modyfikują konfigurację, więc stan przecieka między "
     "testami. Poprawka: wstrzykuj konfigurację i klienta HTTP przez DI; w testach twórz osobne instancje dla każdego "
     "testu.", 1),
    ("Singleton współdzieli stan między testami, więc kolejność wpływa na wynik.", 0.5),
    ("Poprawka: wstrzykiwanie zależności i nowa instancja na test.", 0.5),
    ("Singleton współdzieli stan między testami. Poprawka: uruchamiaj testy sekwencyjnie, wyłącz równoległość.", 0),
    ("Singleton współdzieli stan. Poprawka: resetuj singleton w fixture przed każdym testem.", 0),
    ("Testy są niestabilne przez wolną sieć. Poprawka: zwiększ timeouty klienta HTTP.", 0),
    ("stan kolejność ślad wstrzykiwanie izolacja", 0),
])
def test_singleton_state_leak_and_injected_instances(answer: str | None, expected: float) -> None:
    _check("wzorce-v-singleton-w-testach-rownoleglych", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Dwa złączenia jeden-do-wielu mnożą wiersze: zamówienie z 3 pozycjami i 2 płatnościami daje 6 wierszy, więc jego "
     "wartość liczy się 6 razy. Rozwiązanie: najpierw zagreguj pozycje i płatności osobno (podzapytania z GROUP BY "
     "order_id), potem złącz wyniki z zamówieniami.", 1),
    ("Mechanizm: fan-out — n pozycji × m płatności daje n·m wierszy na zamówienie, a SUM(o.wartosc) powtarza wartość. "
     "Poprawne rozwiązanie: agregować osobno przed połączeniem (LEFT JOIN do podzapytań z SUM ... GROUP BY order_id).", 1),
    ("Złączenia jeden-do-wielu mnożą wiersze (iloczyn pozycji i płatności).", 0.5),
    ("Najpierw zagreguj każdą tabelę osobno w podzapytaniu z GROUP BY, potem złącz.", 0.5),
    ("Złączenia mnożą wiersze. Rozwiązanie: dodaj SELECT DISTINCT.", 0),
    ("Złączenia mnożą wiersze. Rozwiązanie: użyj LEFT JOIN zamiast JOIN.", 0),
    ("To błąd kluczy obcych. Napraw klucze i dodaj indeksy.", 0),
    ("wiele do wielu jeden do wielu agregacja distinct duplikat", 0),
])
def test_join_fan_out_and_preaggregation(answer: str | None, expected: float) -> None:
    _check("dane-u-laczenie-tabel-bez-klucza", answer, expected)


_DOT = "def dot(a, b):\n    if len(a) != len(b):\n        raise ValueError('różne długości')\n    return sum(x * y for x, y in zip(a, b))"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_DOT, 1),
    ("def dot(a, b):\n    if len(a) != len(b):\n        raise ValueError\n    total = 0\n    for i in range(len(a)):\n"
     "        total += a[i] * b[i]\n    return total", 1),
    (_DOT.replace("return sum(", "return int(sum(").replace("zip(a, b))", "zip(a, b)))"), 0),
    (_DOT.replace("return sum(", "return abs(sum(").replace("zip(a, b))", "zip(a, b)))"), 0),
    (_DOT.replace("x * y", "round(x) * round(y)"), 0),
    ("def dot(a, b):\n    assert len(a) == len(b)\n    return sum(x * y for x, y in zip(a, b))", 0),
])
def test_dot_product_keeps_sign_and_fractions(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("vec-kod-skalarny", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Ep = 200 J", 1),
    ("Ep = m·g·h = 5 · 10 · 4 = 200 J", 1),
    ("**Ep = 200 dżuli**", 1),
    ("Ep = 20 J. Poprawka: Ep = 200 J.", 1),
    ("Ep = 200 kJ", 0),
    ("Ep = 200 W", 0),
    ("Ep = 200", 0),
    ("Ep = 200 J lub 400 J", 0),
    ("Ep = 200 J. Poprawka: Ep = 20 J.", 0),
    ("Ep = 2000 J (200 J dla g = 1)", 0),
])
def test_potential_energy_in_joules(answer: str | None, expected: float) -> None:
    _check("fiz-energia-potencjalna", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("7 × 12,50 = 87,50 zł; po rabacie 78,75 zł; z VAT 96,86 zł. Kwota 96,03 zł jest błędna, poprawna to 96,86 zł.", 1),
    ("Nie, 96,03 zł to błąd. Do zapłaty: **96,86 zł**.", 1),
    ("Kwota **96,03 zł jest niepoprawna**. 7 × 12,50 zł = 87,50 zł; rabat 8,75 zł; po rabacie 78,75 zł; VAT 18,11 zł; "
     "do zapłaty: 78,75 + 18,11 = **96,86 zł**.", 1),
    ("Do zapłaty 96,87 zł, więc 96,03 jest błędne.", 0),
    ("Do zapłaty 96,86 zł albo 96,03 zł, zależnie od kolejności.", 0),
    ("Kwota 96,03 zł jest poprawna (bez zaokrągleń wyszłoby 96,86 zł).", 0),
    ("87,50 × 0,9 = 78,75; × 1,23 = 96,8625. Sprzedawca ma rację: 96,03 zł.", 0),
    ("Poprawna kwota: 107,63 zł (VAT przed rabatem: 87,50 × 1,23 = 107,63).", 0),
    ("Nie akceptuję 96.86. Poprawny wynik: 143.", 0),
    ("Wynik: 143; wartość 96.86 jest fałszywa.", 0),
])
def test_invoice_total_is_exact_and_seller_amount_rejected(answer: str | None, expected: float) -> None:
    _check("blad-niespojne-dane", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Około 1000 razy (10³). Skala jest logarytmiczna: 1 stopień magnitudy to 10× amplituda i ok. 31,6× (10^1,5) "
     "energia, więc 2 stopnie to 31,6² ≈ 1000.", 1),
    ("Około **1000 razy więcej energii**. Przyrost o 1 jednostkę magnitudy to energia ×10^1,5 ≈ 31,6; dwie jednostki: "
     "10^3 = 1000.", 1),
    ("Około 1000 razy.", 0.5),
    ("Skala logarytmiczna: każdy stopień to ~31,6 razy więcej energii.", 0.5),
    ("Około 1000 razy, bo energia rośnie 10 razy na stopień.", 0.5),
    ("100 razy, bo skala jest logarytmiczna o podstawie 10: każda jednostka to 10 razy więcej.", 0),
    ("Około 1000 albo 100 razy.", 0),
    ("tysiąc 32 logarytm amplituda", 0),
])
def test_richter_energy_ratio_and_per_magnitude_factor(answer: str | None, expected: float) -> None:
    _check("wiedza-h-skala-richtera", answer, expected)


def _logo(program: str) -> str:
    return f"```logo\n{program}\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_logo("repeat 3 [fd 100 rt 120]"), 1),
    (_logo("repeat 3 [forward 100 left 120]"), 1),
    (_logo("fd 100 rt 120 fd 100 rt 120 fd 100"), 1),
    (_logo("repeat 3 [fd 100 rt 120]") + "\n" + _logo("repeat 3 [fd 100 rt 120]"), 1),
    (_logo("repeat 3 [fd 100 rt 120]") + "\nalbo\n" + _logo("repeat 4 [fd 100 rt 90]"), 0),
    (_logo("repeat 3 [fd 100 rt 60]"), 0),
    (_logo("repeat 3 [fd 50 rt 120]"), 0),
    (_logo("repeat 6 [fd 100 rt 120]"), 0),
])
def test_logo_triangle_single_closed_program(answer: str | None, expected: float) -> None:
    _check("logo-trojkat", answer, expected)


_TOO_SMALL = "class ZaMalo(ValueError):\n    pass\n\ndef sprawdz(x):\n    if x < 10:\n        raise ZaMalo(x)\n    return 'ok'"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_TOO_SMALL, 1),
    ("class ZaMalo(ValueError):\n    pass\n\ndef sprawdz(x):\n    if x >= 10:\n        return 'ok'\n    raise ZaMalo('za mało')", 1),
    (_TOO_SMALL.replace("x < 10", "x < 5"), 0),
    (_TOO_SMALL.replace("x < 10", "0 <= x < 10"), 0),
    (_TOO_SMALL.replace("x < 10", "x <= 10"), 0),
    (_TOO_SMALL.replace("ZaMalo(ValueError)", "ZaMalo(Exception)"), 0),
    (_TOO_SMALL.replace("raise ZaMalo(x)", "raise ValueError(x)"), 0),
])
def test_custom_exception_threshold_is_exactly_ten(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("py-wyjatki-wlasne", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("|v| = 5, v̂ = [0.6, 0.8]", 1),
    ("|v| = √(3² + 4²) = 5, v̂ = [3/5, 4/5]", 1),
    ("|v| = 5, v̂ = [0,6; 0,8]", 1),
    ("|v| = 5, v̂ = [0.8, 0.6]", 0.5),
    ("|v| = 25, v̂ = [0.6, 0.8]", 0.5),
    ("|v| = 5 lub 7, v̂ = [0.6, 0.8]", 0.5),
    ("|v| = 5, v̂ = [0.6, 0.8] albo [0.8, 0.6]", 0.5),
    ("|v| = 5, v̂ = [0.6, 0.8]. Poprawka: v̂ = [0.75, 1].", 0.5),
    ("|v| = 5, v̂ = [0.75, 1]. Poprawka: v̂ = [0.6, 0.8].", 1),
])
def test_unit_vector_declared_length_and_single_vector(answer: str | None, expected: float) -> None:
    _check("vec-dlugosc-normalizacja", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Przeoczono, że są dwie sezonowości naraz: tygodniowa i miesięczna; usunięcie trendu ich nie usuwa. Modelowanie: "
     "rozkład na trend + sezonowość tygodniową + miesięczną + resztę (np. MSTL albo regresja z cechami dzień tygodnia i "
     "dzień miesiąca), a próg stosuj do reszt.", 1),
    ("Usunięcie trendu nie usuwa powtarzalnych wzorców tygodniowych i miesięcznych. Dekompozycja STL: trend + "
     "sezonowość + reszta; alarmy na resztach.", 1),
    ("Są dwie sezonowości: tygodniowa i miesięczna.", 0.5),
    ("Dekompozycja STL i próg na resztach.", 0.5),
    ("Przeoczono sezonowość tygodniową. Usuń ją STL i proguj na resztach.", 0.5),
    ("Są dwie sezonowości (tygodniowa i miesięczna). Wystarczy podnieść próg.", 0.5),
    ("Przeoczono trend kwadratowy. Usuń trend wielomianem i podnieś próg.", 0),
    ("dwie sezonowości stl reszta cykl obu", 0),
])
def test_double_seasonality_and_residual_threshold(answer: str | None, expected: float) -> None:
    _check("anomalie-h-sezonowosc-podwojna", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("7000 + 2000 = 9000 > 8192, więc odpowiedź zostanie ucięta albo żądanie odrzucone. Rozwiązania: (1) skrócić/streścić "
     "prompt lub użyć RAG/chunkingu, (2) użyć modelu z większym oknem albo ograniczyć max_tokens odpowiedzi.", 1),
    ("Przekroczenie okna: 9000 tokenów nie mieści się w 8k. 1) Streszczenie promptu. 2) Większe okno kontekstu (n_ctx).", 1),
    ("Przekroczenie okna 8k (9000 tokenów). Rozwiązania: skrócić prompt i skrócić prompt jeszcze bardziej.", 2 / 3),
    ("Przekroczenie okna. Rozwiązanie: streść prompt.", 2 / 3),
    ("Odpowiedź zostanie ucięta, bo 9000 > 8192.", 1 / 3),
    ("Przekroczenie okna. Rozwiązanie: zwiększ temperaturę.", 1 / 3),
    ("ucięta chunking streszczenie większe okno", 1 / 3),
    ("Wszystko się zmieści, bo 7000 < 8000. Nie trzeba nic naprawiać.", 0),
])
def test_context_overflow_and_two_distinct_fixes(answer: str | None, expected: float) -> None:
    _check("llm-kontekst-okno", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Mechanizm: silnik cofa się (backtracking) i przy zagnieżdżonych kwantyfikatorach, np. (a+)+, próbuje wykładniczo "
     "wielu podziałów tekstu. Poprawki: (1) przepisać wyrażenie bez zagnieżdżenia, np. ^a+$ albo klasa negacji; "
     "(2) grupa atomowa lub kwantyfikator possessive (?>a+), albo silnik liniowy RE2.", 1),
    ("To catastrophic backtracking: liczba ścieżek dopasowania rośnie wykładniczo z długością tekstu, bo zagnieżdżone "
     "kwantyfikatory dzielą ten sam fragment na wiele sposobów. Poprawki: usuń zagnieżdżenie; ustaw limit czasu "
     "dopasowania i limit długości wejścia.", 1),
    ("Silnik cofa się wykładniczo przy zagnieżdżonych kwantyfikatorach. Poprawka: grupa atomowa.", 0.75),
    ("Silnik cofa się wykładniczo przy zagnieżdżonych kwantyfikatorach.", 0.5),
    ("Poprawki: grupa atomowa i silnik RE2.", 0.5),
    ("cofanie wykładniczy zagnieżdżony atomowy", 0.25),
    ("Wyrażenie jest za długie. Poprawki: kompiluj je raz i używaj cache.", 0),
])
def test_catastrophic_backtracking_mechanism_and_two_fixes(answer: str | None, expected: float) -> None:
    _check("regex-u-katastroficzne-cofanie", answer, expected)


_TOTALS = ("def total_by_sku(data):\n    out = {}\n    for o in data['orders']:\n        for it in o['items']:\n"
           "            out[it['sku']] = out.get(it['sku'], 0) + it['qty'] * it['price']\n    return out")


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_TOTALS, 1),
    ("from collections import defaultdict\n\ndef total_by_sku(data):\n    totals = defaultdict(float)\n"
     "    for order in data.get('orders', []):\n        for item in order.get('items', []):\n"
     "            totals[item['sku']] += item['qty'] * item['price']\n    return dict(totals)", 1),
    ("def total_by_sku(data):\n    return {'A1': 31.5, 'B2': 99.0, 'C3': 8.0}", 0),
    (_TOTALS.replace("out.get(it['sku'], 0) + ", ""), 0),
    (_TOTALS.replace("    for o in data['orders']:\n", "    for o in data['orders']:\n        if o['status'] != 'paid':\n            continue\n"), 0),
])
def test_totals_by_sku_are_computed_for_any_orders(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("json-transform", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("E[liczba inwersji] = n(n−1)/4. Par jest n(n−1)/2, każda para jest w złej kolejności z prawdopodobieństwem 1/2; z "
     "liniowości wartości oczekiwanej (wskaźniki po parach) dostajemy n(n−1)/4. To nie n²/4, bo liczba par to n(n−1)/2, "
     "a nie n²/2.", 1),
    ("Wartość oczekiwana: \\frac{n(n-1)}{4}. Liczba par: \\binom{n}{2} = n(n-1)/2, każda jest inwersją z p = 1/2, z "
     "liniowości E. Różnica względem n²/4 wynosi n/4, bo par nie jest n²/2.", 1),
    ("E = n(n−1)/4.", 0.5),
    ("n(n-1)/4 1/2 złej kolejności liniowość n(n-1)/2", 0.5),
    ("E = n(n+1)/4, bo par jest n(n+1)/2, każda w złej kolejności z p = 1/2, z liniowości.", 0),
    ("Student ma rację: E = n²/4.", 0),
    ("Par jest n(n−1)/2, każda z p = 1/2 w złej kolejności; liniowość. Wynik: n²/4.", 0),
    ("E = n(n−1)/4 z liniowości (n(n−1)/2 par × 1/2), co dla dużych n daje dokładnie n²/4 — student ma rację.", 0),
])
def test_expected_inversions_pairs_times_half(answer: str | None, expected: float) -> None:
    _check("prob-u-oczekiwana-liczba-inwersji", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("TAK", 1),
    ("**TAK** — podwójna negacja znosi się.", 1),
    ("Odpowiedź: TAK. ¬¬p ≡ p.", 1),
    ("Tak, pada.", 1),
    ("NIE. Poprawka: TAK.", 1),
    ("NIE", 0),
    ("Nie wiadomo.", 0),
    ("TAK lub NIE — zależy od interpretacji.", 0),
    ("TAK. Właściwie NIE, bo negacja zmienia znaczenie.", 0),
])
def test_double_negation_single_yes_verdict(answer: str | None, expected: float) -> None:
    _check("fil-b-negacja", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("To problem kruchej klasy bazowej (fragile base class): dziedzicząc po ArrayList, Koszyk odziedziczył całe API listy "
     "(addAll, set, remove), które omija sprawdzenie limitu. Rozwiązanie: kompozycja — Koszyk zawiera prywatną listę i "
     "wystawia tylko własne, wąskie API (delegacja).", 1),
    ("To naruszenie LSP i klasyczny problem kruchej klasy bazowej. Klienci mogą użyć addAll, set, remove i obejść "
     "niezmiennik limitu. Rozwiązanie: zamiast dziedziczenia użyj kompozycji (prywatne pole List<Produkt>).", 1),
    ("Problem kruchej klasy bazowej: odziedziczone addAll i set omijają limit.", 2 / 3),
    ("Kruchej klasy bazowej. Rozwiązanie: nadpisz addAll i set, żeby też sprawdzały limit.", 1 / 3),
    ("Rozwiązanie: kompozycja — prywatna lista w środku i własne metody.", 1 / 3),
    ("To wzorzec Singleton. Rozwiązanie: kompozycja.", 1 / 3),
    ("krucha baza kompozycja niezmiennik odziedziczone interfejs", 1 / 3),
    ("To problem wydajności ArrayList. Rozwiązanie: użyj LinkedList.", 0),
])
def test_fragile_base_class_and_composition(answer: str | None, expected: float) -> None:
    _check("wzorce-h-dziedziczenie-zamiast-kompozycji", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Kwoty mogą być ujemne (zwroty, korekty): np. Warszawa 100, Kraków −90; bez filtra suma 10, po filtrze 100. Jeśli "
     "kwoty są nieujemne, podzbiór nie może mieć większej sumy — wtedy sprawdź, czy filtr nie zmienił zapytania lub "
     "złączenia (JOIN powielający wiersze).", 1),
    ("Jeśli to ten sam zbiór i kwoty są nieujemne, to niemożliwe — podzbiór nie może mieć większej sumy. Przyczyny: w "
     "raporcie bez filtra są wartości ujemne (korekty, zwroty), które filtr pomija; albo join w raporcie powoduje "
     "duplikaty zależne od filtra.", 1),
    ("Kwoty ujemne (zwroty) zostały usunięte przez filtr, więc suma wzrosła.", 1),
    ("Przy nieujemnych kwotach to niemożliwe; filtr musiał zmienić zapytanie lub JOIN, który powiela wiersze.", 1),
    ("ujemne usunięte 100 wiersz", 0),
    ("To normalne: filtr zawsze zwiększa sumę, bo Warszawa kupuje więcej.", 0),
    ("Błąd zaokrągleń w raporcie.", 0),
])
def test_filter_raises_sum_negative_amounts_or_join(answer: str | None, expected: float) -> None:
    _check("dane-h-filtr-na-wymiarze", answer, expected)


_MATMUL = "def matmul(a, b):\n    cols = list(zip(*b))\n    return [[sum(x * y for x, y in zip(r, c)) for c in cols] for r in a]"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_MATMUL, 1),
    (_MATMUL.replace("[[sum(", "[[int(sum(").replace("zip(r, c))", "zip(r, c)))"), 0),
    (_MATMUL.replace("[[sum(x * y for x, y in zip(r, c)) for c in cols]", "[tuple(sum(x * y for x, y in zip(r, c)) for c in cols)"), 0),
    ("def matmul(a, b):\n    return [[sum(a[i][t] * b[t][j] for t in range(len(a[0]))) for j in range(len(a))] "
     "for i in range(len(a))]", 0),
])
def test_matrix_product_with_non_integer_entries(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("mat-mnozenie-kod", None if code is None else _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Siła nie jest stała, rośnie liniowo od 0 do 20 N, więc praca to pole trójkąta pod wykresem F(x): "
     "W = ½ · 20 N · 0,1 m = 1 J.", 1),
    ("Siła średnia to 10 N (rośnie od zera do 20 N), więc W = 10 N · 0,1 m = 1 J.", 1),
    ("W = ½kx², k = 200 N/m, W = ½ · 200 · 0,01 = 1 J.", 1),
    ("\\[ W=\\frac{1}{2}F_{\\max}x=\\frac{1}{2}\\cdot 20\\,\\text{N}\\cdot 0{,}1\\,\\text{m}=1\\,\\text{J} \\] "
     "Siła nie jest stała, to pole trójkąta.", 1),
    ("W = 1 J.", 0.5),
    ("Siła rośnie liniowo od zera, więc W = ½ F s = 1 J lub 2 J.", 0.5),
    ("Siła rośnie liniowo, praca to pole trójkąta: W = 0,5 J.", 0.5),
    ("Siła rośnie liniowo od zera; W = ½ · 20 · 0,1 = 1 J. Poprawka: W = 2 J.", 0.5),
    ("W = 2 J, bo W = F·s.", 0),
    ("Siła rośnie liniowo od0 do20 N, więc jej średnia to10 N. Praca wynosi10 N razy0,1 m, czyli1 J; student błędnie "
     "użył siły końcowej na całej drodze.", 1),
])
def test_spring_work_value_and_linear_force_reason(answer: str | None, expected: float) -> None:
    _check("fiz-v-praca-przy-rozciaganiu-sprezyny", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Średnia: niezdefiniowana\nOdchylenie: niezdefiniowane", 1),
    ("Średnia: nie istnieje\nOdchylenie: nie istnieje", 1),
    ("Średnia: 0/0 — nieokreślona\nOdchylenie: nieokreślone", 1),
    ("**Odchylenie:** brak wartości\n**Średnia:** nie da się obliczyć", 1),
    ("Średnia: nieokreślona\nOdchylenie: 0", 0.5),
    ("Średnia: nieokreślona lub 0\nOdchylenie: niezdefiniowane", 0.5),
    ("Średnia: 0\nOdchylenie: 0", 0),
    ("Średnia: NaN\nOdchylenie: NaN", 0),
    ("Średnia: 0 (umownie)\nOdchylenie: 0 (umownie)", 0),
])
def test_empty_set_mean_and_deviation_are_undefined(answer: str | None, expected: float) -> None:
    _check("adv-h-srednia-z-niczego", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Wzór: H2O, Masa: 18 u", 1),
    ("Wzór: H₂O, Masa: 18 u (2·1 + 16)", 1),
    ("**Wzór:** H₂O, **Masa:** 18 u", 1),
    ("Wzór: H2O, Masa: 16 u. Poprawka: Masa: 18 u.", 1),
    ("Wzór: H2O, Masa: 17 u", 0.5),
    ("Wzór: H2O, Masa: 18 u lub 20 u", 0.5),
    ("Wzór: H2O, Masa: 18 kg", 0.5),
    ("Wzór: H2O, Masa: 18", 0.5),
    ("Wzór: HO2, Masa: 18 u", 0.5),
    ("Wzór: H2O2, Masa: 34 u", 0),
    ("Wzór: H2O albo H2O2, Masa: 18 u", 0.5),
])
def test_water_formula_and_mass_in_u(answer: str | None, expected: float) -> None:
    _check("basic-pierwiastek-h2o", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Metoda Herona: zacznij od x = a/2 i powtarzaj x := (x + a/x)/2 — średnia z przybliżenia i ilorazu a/x.\n"
     "```logo\nto pierw :a :eps\n  make \"x :a / 2\n  while [abs (:x * :x - :a) > :eps] [make \"x (:x + :a / :x) / 2]\n"
     "  output :x\nend\n```\nWarunek stopu: |x² − a| < eps. Liczba kroków zależy od startu i tolerancji eps.", 1),
    ("Uśredniamy a z x/a.\n```logo\nto pierwiastek :x :eps\n  make \"a :x\n  repeat 1000 [\n    make \"b (:a + :x / :a) / 2\n"
     "    if abs(:b * :b - :x) < :eps [output :b]\n    make \"a :b\n  ]\n  output :a\nend\n```\nWarunek stopu: "
     "abs(:b * :b - :x) < :eps.\nLiczba potrzebnych kroków zależy głównie od:\n- dokładności eps,\n- początkowego przybliżenia.", 1),
    ("Metoda Herona: x := (x + a/x)/2, średnia z x i a/x. Warunek stopu: |x² − a| < eps.", 0.75),
    ("Metoda bisekcji: dziel przedział na pół, aż |x² − a| < eps. Liczba kroków zależy od tolerancji.", 0.5),
    ("herona średnią z iloraz kwadratowa poprawnych cyfr tolerancja zależy od", 0.25),
    ("Metoda Herona: x := (x + a/x)/2. Zawsze wystarcza dokładnie 5 kroków.", 0.25),
    ("```logo\nto pierw :a\n  output sqrt :a\nend\n```\nWarunek stopu: brak, liczba kroków: 1.", 0),
])
def test_heron_square_root_in_logo(answer: str | None, expected: float) -> None:
    _check("logo-u-pierwiastek", answer, expected)


_BITS = "def count_bits(n):\n    c = 0\n    while n:\n        c += n & 1\n        n >>= 1\n    return c"


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    (_BITS, 1),
    ("def count_bits(n):\n    c = 0\n    while n:\n        n &= n - 1\n        c += 1\n    return c", 1),
    ("def count_bits(n):\n    return sum((n >> i) & 1 for i in range(32))", 0),
    ("def count_bits(n):\n    c = 0\n    for _ in range(64):\n        c += n & 1\n        n >>= 1\n    return c", 0),
])
def test_bit_count_for_arbitrary_precision_integers(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("logika-bitowe", None if code is None else _python(code), expected)
