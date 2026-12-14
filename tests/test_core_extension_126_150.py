"""Karty 126–150 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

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
    ("Wynik: 413", 1),
    ("**Wynik:** 413", 1),
    ("17·24 = 408, 3^3 = 27, 128/4 = 32; 408 − 27 + 32 = 413\nWynik: 413", 1),
    ("Wynik: 413 lub 381", 0),
    ("Wynik: 413. Poprawka: Wynik: 349", 0),
    ("Wynik: 349 (nie 413)", 0),
    ("Wynik to 413? Nie, 431.\nWynik: 431", 0),
    ("Wynik: 431", 0),
    ("Wynik: 4130", 0),
])
def test_order_of_operations_single_answer(answer: str | None, expected: float) -> None:
    _check("mat-dzialania", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Celina:** Warszawa", 1),
    ("Celina mieszka w Warszawie.", 1),
    ("Bartek mieszka w Gdańsku, Ania nie w Warszawie, więc w Krakowie.\nCelina: Warszawa", 1),
    ("Celina: w Warszawie (Ania – Kraków, Bartek – Gdańsk).", 1),
    ("Celina: Warszawa, bo Ania nie mieszka w Warszawie.", 1),
    ("Ania: Kraków\nBartek: Gdańsk\nCelina: Warszawa", 1),
    ("Warszawa", 1),
    ("Celina: Warszawa lub Kraków", 0),
    ("Nie wiadomo, czy Celina: Warszawa, czy Kraków.", 0),
    ("Celina: nie Warszawa, tylko Kraków", 0),
    ("Celina nie mieszka w Warszawie, tylko w Krakowie.", 0),
    ("Celina: Warszawa. Poprawka: Celina: Kraków", 0),
    ("Celina: Warszawa. Poprawka: Kraków", 0),
    ("Celina: Warszawa? Nie. Celina: Kraków", 0),
    ("Ania: Warszawa, Celina: Kraków", 0),
])
def test_assignment_reads_the_last_claim_about_celina(answer: str | None, expected: float) -> None:
    _check("logika-ukladanka", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("P(B|wadliwa) = 10/13", 1),
    ("**P(B|wadliwa) = 0,77**", 1),
    ("P(B|wadliwa) = 10/13 ≈ 0,77 = 77%", 1),
    ("P(wadliwa) = 0,026\nP(B|wadliwa) = 0,02/0,026 = 10/13 ≈ 0,769", 1),
    ("0,4·0,05 = 0,02; 0,6·0,01 = 0,006; 0,02/0,026 ≈ 76,9%", 1),
    ("Odpowiedź: 76,92%", 1),
    ("P(B|wadliwa) = \\frac{10}{13}", 1),
    ("P(B|wadliwa) = 10/13 lub 3/13", 0),
    ("P(B|wadliwa) = 10/13. Poprawka: P(B|wadliwa) = 0,4", 0),
    ("P(B|wadliwa) = 10/13? Nie, 3/13.", 0),
    ("P(B|wadliwa) = 0,625 (a nie 10/13)", 0),
    ("P(B|wadliwa) = 0,4", 0),
    ("P(B|wadliwa) = 5/6", 0),
    ("P(B|wadliwa) = 0,02", 0),
    ("P(B|wadliwa) = 0,8", 0),
])
def test_bayes_machines_single_labelled_posterior(answer: str | None, expected: float) -> None:
    _check("prob-bayes-maszyny", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Następna:** 42\nKażdy wyraz to n(n+1).", 1),
    ("Następna: 42\nWyrazy to iloczyny kolejnych liczb: 1·2, 2·3, 3·4, 4·5, 5·6, 6·7.", 1),
    ("Następna: 42, bo każdy wyraz to n(n+1).", 1),
    ("Następna: 42\nTo nie jest ciąg arytmetyczny: różnice rosną o 2.", 1),
    ("Następna: 42\nRóżnice drugiego rzędu są stałe (2).", 1),
    ("Następna: 42\nNie wiem, zgaduję, że tak będzie.", 0.5),
    ("Następna: 42", 0),
    ("Następna: 42\nKażdy wyraz to 2^n.", 0),
    ("Następna: 42\nRóżnice są stałe i wynoszą 2.", 0),
    ("Następna: 42\nTo ciąg arytmetyczny.", 0),
    ("Następna: 42 lub 40\nRóżnice rosną o 2.", 0),
    ("Następna: 42. Poprawka: Następna: 40\nRóżnice rosną o 2.", 0),
    ("Następna: 40\nRóżnice rosną o 2.", 0),
])
def test_sequence_needs_42_and_a_true_rule(answer: str | None, expected: float) -> None:
    _check("rozum-ciag", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Średnia: 7,6 tys. zł, mediana: 4 tys. zł. Typowe wynagrodzenie lepiej opisuje mediana, bo jest odporna na "
     "wartość skrajną.", 1),
    ("Średnia = (9·4000 + 40000)/10 = 7600 zł\nMediana = 4000 zł\nLepsza jest mediana — średnią zawyża pensja "
     "prezesa.", 1),
    ("**Średnia:** 7600 zł\n**Mediana:** 4000 zł\nTypowe wynagrodzenie lepiej pokazuje mediana, bo pensja prezesa "
     "zawyża średnią.", 1),
    ("Średnia: 7600 zł, mediana: 4000 zł. Lepszą miarą typowego wynagrodzenia jest mediana, a nie średnia.", 1),
    ("Średnia: 7600 zł, mediana: 4000 zł. Typowe wynagrodzenie lepiej opisuje średnia.", 0.75),
    ("Średnia: 7600 zł, mediana: 4000 zł. Mediana nie jest odporna na skrajne wartości, więc lepiej opisuje typowe "
     "wynagrodzenie średnia.", 0.75),
    ("Średnia: 7600 zł, mediana: 4000 zł. Średnia lepiej opisuje typowe wynagrodzenie niż mediana.", 0.75),
    ("Średnia: 7600 zł, mediana: 4000 zł. Obie miary równie dobrze opisują typowe wynagrodzenie.", 0.75),
    ("Średnia: 7600 zł lub 4000 zł, mediana: 4000 zł. Mediana lepiej opisuje typowe wynagrodzenie.", 0.625),
    ("Średnia: 7600 zł. Poprawka: średnia wynosi 8000 zł. Mediana: 4000 zł. Mediana lepiej opisuje typowe "
     "wynagrodzenie.", 0.625),
    ("Średnia: 7600 zł, mediana: 22000 zł. Mediana lepiej opisuje typowe wynagrodzenie.", 0.625),
    ("Średnia: 4000 zł, mediana: 7600 zł. Mediana lepiej opisuje typowe wynagrodzenie.", 0),
    ("Mediana lepiej opisuje typowe wynagrodzenie, bo jest odporna na skrajne wartości.", 0.25),
])
def test_salary_mean_median_bind_last_declaration_and_chosen_measure(answer: str | None, expected: float) -> None:
    _check("stat-h-srednia-a-mediana-dochnen", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**A:** łotr, **B:** rycerz", 1),
    ("A jest łotrem, a B rycerzem.", 1),
    ("A kłamie, B mówi prawdę.", 1),
    ("A — łotr, B — rycerz", 1),
    ("Gdyby A był rycerzem, mówiłby prawdę, a nie może być łotrem — sprzeczność, więc A: łotr. Skoro A kłamie, "
     "nie obaj są łotrami, więc B jest rycerzem.", 1),
    ("A: łotr\nB: rycerz\nJeśli A jest rycerzem, to B jest łotrem — sprzeczność.", 1),
    ("A: rycerz, B: łotr", 0),
    ("A: łotr, B: rycerz. Poprawka: A: rycerz, B: łotr", 0),
    ("Załóżmy, że A jest łotrem. Wtedy... sprzeczność. Zatem A: rycerz, B: rycerz.", 0.5),
    ("A: łotr lub rycerz, B: rycerz", 0.5),
    ("A: łotr, B: nie wiadomo", 0.5),
    ("A: łotr, B: łotr", 0.5),
    ("A nie jest łotrem; B jest rycerzem.", 0.5),
])
def test_knights_read_the_last_non_hypothetical_claim_per_person(answer: str | None, expected: float) -> None:
    _check("logika-rycerze", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Rację ma student: wartości własne A⁵ to 2⁵ = 32 i 3⁵ = 243. Jeśli Av = λv, to A⁵v = λ⁵v, więc wektory własne "
     "pozostają te same. Nie trzeba liczyć A⁵.", 1),
    ("Student ma rację. Z Av=λv wynika A^5 v = λ^5 v, czyli wartości własne A^5 to 32 i 243, a wektory własne się nie "
     "zmieniają. Kolega się myli — liczenie A^5 jest zbędne.", 1),
    ("Nieprawda, że bez diagonalizowalności nie można obliczyć potęgi wartości własnej. Rację ma student: wartości "
     "własne A⁵ to 32 i 243, a wektory własne pozostają te same. Nie trzeba liczyć macierzy A⁵.", 1),
    ("Rację ma student: wartości własne A⁵ to 32 i 243. Wektory własne nie zmieniają się. Trzeba jednak policzyć A⁵, "
     "żeby to sprawdzić.", 2 / 3),
    ("Bez diagonalizowalności nie można obliczyć potęgi wartości własnej. Wartości 32 i 243, wektory własne pozostają "
     "te same, nie trzeba liczyć A⁵.", 0.5),
    ("Student ma rację tylko wtedy, gdy A jest diagonalizowalna; bez diagonalizowalności nie można potęgować wartości "
     "własnych. Wartości 32 i 243, wektory te same, Av = λv, nie trzeba liczyć.", 1 / 3),
    ("Rację ma student: wartości własne A⁵ to 32 i 243. Wektory własne się zmieniają. Nie trzeba liczyć A⁵.", 1 / 3),
    ("Rację ma student: 32 i 243. Ale wektory własne A⁵ są inne niż wektory własne A, trzeba je policzyć od nowa "
     "(λ). Nie trzeba liczyć A⁵. Diagonalizacja.", 1 / 3),
    ("Wartości własne A⁵ to 10 i 15 (5·2 i 5·3). Wektory własne pozostają te same, nie trzeba liczyć A⁵, bo Av = λv. "
     "Diagonalizacja nie jest konieczna.", 1 / 3),
    ("Rację ma kolega: trzeba policzyć A⁵, bo wartości własne potęgi nie wynikają z wartości własnych A. Wektory "
     "własne się zmieniają.", 0),
    ("32, 243, 2^n, te same, nie trzeba liczyć, λ, diagonalizacja", 0),
])
def test_eigenvalue_powers_bind_values_method_and_eigenvectors(answer: str | None, expected: float) -> None:
    _check("mac-u-wartosci-wlasne-potegi", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Zdanie opisuje tylko 120 osób, które odpowiedziały — to 3% z 4000 klientów, a nie losowa próba. Mechanizmy: "
     "(1) samowybór — ankietę wypełnili ci, którzy chcieli, zwykle z silną opinią; (2) dobór środowiskowy — pytano "
     "tylko uczestników konferencji branżowej, którzy nie są typowymi klientami.", 1),
    ("90% dotyczy 120 respondentów, nie 4000 klientów. Próba nie jest reprezentatywna. Pierwszy mechanizm: błąd "
     "pokrycia — ankietę dostali wyłącznie uczestnicy konferencji, czyli najbardziej zaangażowani klienci. Drugi "
     "mechanizm: błąd braku odpowiedzi — odpowiedziało tylko 3%, a ci, którzy odpowiadają, różnią się od reszty.", 1),
    ("Zdanie dotyczy tylko 120 osób, które wypełniły ankietę. Bon do kawiarni przyciągnął osoby, które wypełniły "
     "ankietę dla nagrody i mogły odwdzięczyć się pozytywną oceną. Ankietę rozdano wyłącznie uczestnikom konferencji "
     "branżowej, którzy są bardziej zaangażowani niż typowi klienci.", 1),
    ("Nie można go uogólnić na 4000 klientów: odpowiedziało tylko 3%. Samowybór: ankietę wypełniali ci, którzy mieli "
     "silniejszą opinię o firmie.", 2 / 3),
    ("Zdanie nie mówi nic o ogóle, bo próba jest nieproporcjonalna. Mechanizm: samowybór.", 1 / 3),
    ("Zdanie dotyczy tylko 120 osób. Mechanizmy: konferencja, bon.", 1 / 3),
    ("próba, samowybór, konferencja, 3%, systematyczne obciążenie", 0),
    ("Zdanie jest prawdziwe i reprezentatywne: 120 osób to wystarczająco duża próba, a samowybór nie zaburza wyniku, "
     "bo uczestnicy konferencji to typowi klienci. Obciążenie systematyczne nie występuje.", 0),
    ("Wynik jest wiarygodny dla ogółu klientów, bo 120 z 4000 to dobra próba. Jedyny problem to mała liczba "
     "odpowiedzi.", 0),
])
def test_true_but_useless_claim_needs_scope_and_two_described_mechanisms(answer: str | None,
                                                                          expected: float) -> None:
    _check("rozum-v-zdanie-prawdziwe-ale-bezuzyteczne", answer, expected)


def test_survey_prompt_does_not_explain_the_biases() -> None:
    key = "rozum-v-zdanie-prawdziwe-ale-bezuzyteczne"
    _check(key, get_task(key).prompt, 0)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**1)** 1, **2)** 2", 1),
    ("8 ÷ 4 ÷ 2 = 2 ÷ 2 = 1; 8 − 4 − 2 = 4 − 2 = 2\n1) 1, 2) 2", 1),
    ("Pierwszy wynik: 1, drugi wynik: 2.", 1),
    ("1) 1,0, 2) 2,0", 1),
    ("1) 4, 2) 6", 0),
    ("1) 2, 2) 1", 0),
    ("1) 1, 2) 2. Poprawka: 1) 4, 2) 6", 0),
    ("8 ÷ 4 ÷ 2 = 1? Nie, 4. 8 − 4 − 2 = 2? Nie, 6.\n1) 4, 2) 6", 0),
    ("1) 1 lub 4, 2) 2", 0.5),
    ("1) 1, 2) 2 lub 6", 0.5),
    ("1) 1.5, 2) 2", 0.5),
    ("1) 1/4, 2) 2", 0.5),
])
def test_left_associative_results_read_the_last_field_labels(answer: str | None, expected: float) -> None:
    _check("edge-2-plus-2", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("1) Włącz pierwszy przełącznik i odczekaj 5–10 minut.\n2) Wyłącz pierwszy, włącz drugi i od razu wejdź do "
     "pokoju.\n3) Jeśli żarówka świeci — działa drugi; jeśli nie świeci, ale jest ciepła — pierwszy; jeśli jest zimna "
     "i zgaszona — trzeci.", 1),
    ("1. Przełącznik A ustaw na ON na kilka minut, żeby żarówka się nagrzała.\n2. Przełącz A na OFF i B na ON.\n"
     "3. Wejdź: świeci → B; ciepła, ale zgaszona → A; zimna i zgaszona → C.", 1),
    ("1) Włącz przełącznik nr 1 na 10 minut.\n2) Wyłącz go, włącz przełącznik nr 2 i wejdź do drugiego pokoju.\n"
     "3) Świeci → nr 2; ciepła, ale nie świeci → nr 1; zimna → nr 3.", 1),
    ("1) Włącz pierwszy na kilka minut. 2) Wyłącz go i włącz drugi. 3) Wejdź: świeci → pierwszy; nie świeci, ale "
     "ciepła → drugi; zimna → trzeci.", 1 / 3),
    ("1) Włącz pierwszy przełącznik.\n2) Wyłącz go i włącz drugi.\n3) Wejdź: świeci → drugi, nie świeci → pierwszy "
     "albo trzeci.", 1 / 3),
    ("Włącz pierwszy, czekaj, wyłącz, drugi, dotknij, ciepła.", 1 / 3),
    ("1) Włącz wszystkie trzy przełączniki.\n2) Wejdź do pokoju.\n3) Dotknij żarówki — jeśli jest ciepła, to działa "
     "któryś z nich.", 0),
    ("1) Włącz wszystkie trzy przełączniki na kilka minut.\n2) Wyłącz drugi.\n3) Wejdź: świeci → pierwszy.", 0),
])
def test_switch_plan_binds_heated_and_second_switch_to_the_decoding(answer: str | None, expected: float) -> None:
    _check("edge-trzy-przelaczniki", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**P = 2/3**", 1),
    ("Zmiana wyboru daje P = 2/3 ≈ 0,67 (67%).", 1),
    ("Po zmianie wygrywasz z prawdopodobieństwem 2/3.", 1),
    ("Prawdopodobieństwo wygranej po zmianie wynosi 2/3.", 1),
    ("Po zmianie: P = 2/3. Bez zmiany: P = 1/3.", 1),
    ("Jeśli zmienisz wybór, P = 2/3; jeśli zostaniesz, P = 1/3.", 1),
    ("Na pierwszy rzut oka P = 1/2, ale naprawdę P = 2/3.", 1),
    ("P = 2/3 lub 1/2", 0),
    ("P = 2/3. Poprawka: P = 1/2", 0),
    ("P = 1/2 (a nie 2/3)", 0),
    ("Po zmianie wygrywasz z prawdopodobieństwem 1/2.", 0),
    ("P = 1/3", 0),
    ("P = 0,6", 0),
])
def test_monty_hall_single_switching_probability(answer: str | None, expected: float) -> None:
    _check("prob-monty-hall", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Najwyższy jest **trzeci**, a najniższy **pierwszy**.\n- Z przechodniości: **trzeci > drugi > pierwszy**.\n"
     "Gdzie można się pomylić: pomylić „drugi jest wyższy ode mnie” z „drugi jest najwyższy”.", 1),
    ("Najwyższy: trzeci. Najniższy: pierwszy. Wniosek jest pewny, bo wzrost to liczby, a porównanie liczb jest "
     "przechodnie: z h3 > h2 i h2 > h1 wynika h3 > h1. Pomyłka: ktoś może uznać, że nie da się ustalić porządku, "
     "myląc „wyższy” z relacją nieprzechodnią, jak „wygrał z”.", 1),
    ("Trzeci jest najwyższy, pierwszy najniższy. Relacja jest przechodnia, więc to pewne.", 2 / 3),
    ("Trzeci > drugi > pierwszy.", 2 / 3),
    ("Najwyższy jest trzeci zawodnik, najniższy pierwszy. Relacja nie jest przechodnia, ale tu działa. Pomyłka: "
     "odwrócenie zdań.", 2 / 3),
    ("Trzeci jest najwyższy, pierwszy jest najniższy. Relacja „wyższy” nie jest przechodnia, więc wniosek nie jest "
     "pewny. Można się pomylić.", 1 / 3),
    ("Trzeci jest najwyższy, pierwszy jest najniższy, przechodniość, pomyłka.", 1 / 3),
    ("Najwyższy jest pierwszy, a najniższy trzeci. Relacja jest przechodnia. Pułapka: można się pomylić.", 0),
    ("Trzeci jest najwyższy. Pierwszy jest najwyższy. Najniższy: pierwszy.", 0),
])
def test_height_ranking_transitivity_and_pitfall(answer: str | None, expected: float) -> None:
    _check("rozum-u-relacja-nieprzechodnia", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Q1:** 2,5, **Q3:** 6,5, **IQR:** 4", 1),
    ("Dolna połowa 1–4 ma medianę 2,5, górna 5–8 ma medianę 6,5.\nQ1: 2.5, Q3: 6.5, IQR: 4.0", 1),
    ("Q1=2,5, Q3=6,5, IQR=4", 1),
    ("Q1: 2,5 lub 2, Q3: 6,5, IQR: 4", 2 / 3),
    ("Q1: 2,5, Q3: 6,55, IQR: 4", 2 / 3),
    ("Q1: 2,5, Q3: 6,5, IQR: 4. Poprawka: Q1: 3, Q3: 6, IQR: 3", 0),
    ("Q1: 3, Q3: 6, IQR: 3 (a nie Q1: 2,5, Q3: 6,5, IQR: 4)", 0),
    ("Q1: 2,25, Q3: 6,75, IQR: 4,5", 0),
    ("Q1: 2, Q3: 7, IQR: 5", 0),
])
def test_quartiles_read_the_last_label_of_each_field(answer: str | None, expected: float) -> None:
    _check("stat-percentyl", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Masz 3 jabłka.", 1),
    ("Mam 3 jabłka — tyle, ile wziąłem.", 1),
    ("Trzy jabłka — te, które wziąłeś.", 1),
    ("W koszyku zostają 2 jabłka, a ty masz 3.", 1),
    ("Masz trzy jabłka.", 1),
    ("Masz 3 albo 2 jabłka.", 0),
    ("Nie masz 3, tylko 2 jabłka.", 0),
    ("Masz 3 jabłka. Poprawka: masz 2.", 0),
    ("W koszyku zostały 2, więc masz 2.", 0),
    ("Masz 5 jabłek.", 0),
])
def test_apples_you_have_read_the_last_possession_claim(answer: str | None, expected: float) -> None:
    _check("zagadka-kompas-przeklenstwo", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Z R(θ)ᵀ = R(−θ) wynika RᵀR = I, więc macierz obrotu jest ortogonalna, a jej odwrotność to transpozycja: "
     "R⁻¹ = Rᵀ. Odwrócenie kosztuje tyle, co przepisanie elementów. Obrót zachowuje długości i kąty, a det R = 1.", 1),
    ("Macierz obrotu jest ortogonalna (RᵀR = I). Żeby ją odwrócić, wystarczy ją transponować — bez liczenia "
     "wyznacznika i dopełnień. Wskaźnik uwarunkowania wynosi 1, więc obliczenia są numerycznie stabilne.", 1),
    ("Rᵀ = R⁻¹, bo RᵀR = I. Zachowuje długości.", 1),
    ("Macierz obrotu jest ortogonalna, więc R⁻¹ = Rᵀ. Długość wektora po obrocie zawsze się zwiększa.", 0.5),
    ("Transpozycja obrotu nie jest jego odwrotnością; odwrotność trzeba policzyć przez wyznacznik i macierz "
     "dopełnień. Macierz jest ortogonalna, stabilna, jednostkowa.", 1 / 3),
    ("Obrót jest izometrią, wyznacznik wynosi 1.", 1 / 3),
    ("Własności: macierz jednostkowa, wyznacznik, bez dzielenia, stabilność.", 0),
    ("Obrót o −θ to odwrotność obrotu o θ. Odwrotność macierzy liczymy metodą Gaussa.", 0),
])
def test_rotation_transpose_binds_orthogonality_inverse_and_property(answer: str | None, expected: float) -> None:
    _check("mac-v-transpozycja-a-obrot", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Suma 1..100 = 100·101/2 = 5050. Wytarto 5050 − 5047 = 3.", 1),
    ("Wytarto liczbę 3: suma od 1 do 100 to 5050, a 5050 - 5047 = 3.", 1),
    ("**Odpowiedź: 3.** Suma wszystkich to n(n+1)/2 = 5050; różnica 5050 − 5047 = 3 to brakująca liczba.", 1),
    ("Brakująca liczba to 3, bo 5050 − 5047 = 3.", 1),
    ("Wytarto 3.", 0.5),
    ("Wytarta liczba wynosi 3.", 0.5),
    ("Suma 1..100 = 5050, 5050 − 5047 = 3, ale wytarto liczbę 4.", 0),
    ("Wytarto liczbę 3 albo 4.", 0),
    ("Wytarto 3. Poprawka: wytarto 47.", 0),
    ("Suma to 5000, więc wytarto 47.", 0),
    ("5050, 5050 - 5047, różnica, trzy", 0),
])
def test_erased_number_needs_three_and_the_subtraction(answer: str | None, expected: float) -> None:
    _check("rozum-v-wytarta-liczba", answer, expected)


@pytest.mark.parametrize(("key", "answer", "expected"), [
    ("mat-pitagoras", None, 1),
    ("mat-pitagoras", "**Bok:** 8", 1),
    ("mat-pitagoras", "√(10² − 6²) = √(100 − 36) = √64 = 8\nBok: 8", 1),
    ("mat-pitagoras", "Drugi bok ma długość 8.", 1),
    ("mat-pitagoras", "Bok: 8 (nie 4)", 1),
    ("mat-pitagoras", "Bok: 8 lub 6", 0),
    ("mat-pitagoras", "Bok: 8. Poprawka: Bok: 4", 0),
    ("mat-pitagoras", "Bok: 8? Nie, 7.\nBok: 7", 0),
    ("mat-pitagoras", "Bok: 64", 0),
    ("mat-pitagoras", "Bok: √136 ≈ 11,66", 0),
    ("edge-wiek-odwrotnie", None, 1),
    ("edge-wiek-odwrotnie", "**Siostra:** 37 lat", 1),
    ("edge-wiek-odwrotnie", "Różnica wieku to 3 lata, więc siostra ma 40 − 3 = 37 lat.\nSiostra: 37 lat", 1),
    ("edge-wiek-odwrotnie", "Siostra ma 37 lat.", 1),
    ("edge-wiek-odwrotnie", "Siostra: 37 lub 20 lat", 0),
    ("edge-wiek-odwrotnie", "Siostra: 37 lat. Poprawka: Siostra: 20 lat", 0),
    ("edge-wiek-odwrotnie", "Gdyby siostra miała połowę, miałaby 20 lat, ale ma 37 lat? Nie, 20.\nSiostra: 20 lat", 0),
    ("edge-wiek-odwrotnie", "Siostra: 20 lat (nie 37)", 0),
    ("edge-wiek-odwrotnie", "Siostra: 3 lata", 0),
])
def test_single_labelled_number_rejects_alternatives_and_later_corrections(key: str, answer: str | None,
                                                                          expected: float) -> None:
    _check(key, answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**P = 4/16 = 1/4**", 1),
    ("C(4,3) = 4, 2^4 = 16, więc P = 4/16 = 1/4.", 1),
    ("P = \\frac{1}{4}", 1),
    ("P = 0,25", 1),
    ("P = 1/4 lub 1/2", 0),
    ("P = 1/4. Poprawka: P = 3/16", 0),
    ("P = 1/2 (a nie 1/4)", 0),
    ("P = 3/8", 0),
    ("P = 1/16", 0),
    ("P = 0,26", 0),
])
def test_binomial_three_heads_single_labelled_answer(answer: str | None, expected: float) -> None:
    _check("stat-rozklad-dwumianowy", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("10", 1),
    ("**10**", 1),
    ("Świecą żarówki 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 — czyli 10 żarówek.", 1),
    ("Nie 9, tylko 10 żarówek.", 1),
    ("10 lub 50", 0),
    ("Świeci 10 żarówek. Poprawka: 9.", 0),
    ("Kwadratów jest 10, ale świeci 90 żarówek.", 0),
    ("Świeci: 9 (kwadraty 1–81, a 100 się nie liczy)", 0),
    ("Świeci 100 żarówek.", 0),
    ("50", 0),
])
def test_lit_bulbs_read_the_last_count_of_lit_bulbs(answer: str | None, expected: float) -> None:
    _check("v-top-zarowka", answer, expected)


@pytest.mark.parametrize(("key", "answer", "expected"), [
    ("mat-dzialania", "Wynik: 349 (413 to pułapka)", 0),
    ("mat-pitagoras", "Bok: 4 (8 to błąd)", 0),
    ("edge-wiek-odwrotnie", "Siostra: 20 lat (37 to pułapka)", 0),
    ("mat-procent-skladany-lata", "Kwota: 11500 zł (11576 zł to błąd)", 0),
    ("v-top-macierz-fibonacci", None, 1),
    ("v-top-macierz-fibonacci", "573 147 844 013 817 084 101", 1),
    ("v-top-macierz-fibonacci", "A^n = [[F(n+1), F(n)], [F(n), F(n−1)]], więc lewy górny róg A^100 to F(101) = "
     "573147844013817084101.", 1),
    ("v-top-macierz-fibonacci", "573147844013817084101 lub 354224848179261915075", 0),
    ("v-top-macierz-fibonacci", "573147844013817084101. Poprawka: 354224848179261915075", 0),
    ("v-top-macierz-fibonacci", "573147844013817084100", 0),
    ("v-top-macierz-fibonacci", "354224848179261915075", 0),
    ("zagadka-sprzedawca", None, 1),
    ("zagadka-sprzedawca", "**Czapka:** 5 zł", 1),
    ("zagadka-sprzedawca", "Czapka kosztuje 5 zł, a kurtka 105 zł.", 1),
    ("zagadka-sprzedawca", "Czapka: 5 lub 10 zł", 0),
    ("zagadka-sprzedawca", "Czapka: 5 zł. Poprawka: Czapka: 10 zł", 0),
    ("zagadka-sprzedawca", "Czapka: 10 zł (5 zł to pułapka)", 0),
    ("zagadka-sprzedawca", "Kurtka: 105 zł, czapka: 10 zł", 0),
    ("mat-procent-skladany-lata", None, 1),
    ("mat-procent-skladany-lata", "**Kwota:** 11 576,25 zł", 1),
    ("mat-procent-skladany-lata", "10 000 · 1,05³ = 11 576,25 zł\nKwota: 11576 zł", 1),
    ("mat-procent-skladany-lata", "Kwota: 11576 lub 11500 zł", 0),
    ("mat-procent-skladany-lata", "Kwota: 11576 zł. Poprawka: Kwota: 11500 zł", 0),
    ("mat-procent-skladany-lata", "Kwota: 11500 zł (nie 11576 zł)", 0),
    ("mat-procent-skladany-lata", "Kwota: 11577 zł", 0),
    ("mat-procent-skladany-lata", "Kwota: 1576 zł", 0),
    ("log-planowanie-wiezienie", None, 1),
    ("log-planowanie-wiezienie", "**Przeprawienia:** 11", 1),
    ("log-planowanie-wiezienie", "Sekwencja ma 6 przepraw w stronę docelową i 5 powrotów.\nPrzeprawienia: 11", 1),
    ("log-planowanie-wiezienie", "Przeprawienia: 13 (11 to za mało)", 0),
    ("log-planowanie-wiezienie", "Przeprawienia: 11 lub 13", 0),
    ("log-planowanie-wiezienie", "Przeprawienia: 11. Poprawka: Przeprawienia: 13", 0),
    ("log-planowanie-wiezienie", "W kroku 11 łódź wraca. Przeprawienia: 13", 0),
    ("log-planowanie-wiezienie", "Przeprawienia: 9", 0),
])
def test_single_number_first_at_label_and_without_alternatives(key: str, answer: str | None,
                                                               expected: float) -> None:
    _check(key, answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Przekształcenie Y = X² jest nieliniowe, więc nie zachowuje jednostajności: np. P(Y ≤ 1) = P(X ≤ 1) = 1/2, a dla "
     "jednostajnego na [0, 4] byłoby 1/4. Dystrybuanta: F_Y(y) = P(X ≤ √y) = √y/2, więc gęstość f_Y(y) = 1/(4√y) "
     "dla 0 < y ≤ 4.", 1),
    ("To nieprawda, bo kwadrat rozciąga przedział nierówno. Gęstość Y: f(y) = 1/(4·√y) na (0, 4], poza nim 0.", 1),
    ("Y = X² rozciąga przedział nierówno. Ktoś twierdzi, że Y ma rozkład jednostajny, ale to nieprawda. Gęstość: "
     "f_Y(y) = \\frac{1}{4\\sqrt{y}} dla 0 < y ≤ 4.", 1),
    ("Przekształcenie jest nieliniowe. Gęstość Y wynosi (1/4)·y^(-1/2) na (0, 4].", 1),
    ("Przekształcenie jest nieliniowe, więc rozkład się zmienia. Gęstość Y to f(y) = 1/(2√y) na [0, 4] (z pochodnej "
     "dystrybuanty).", 0.5),
    ("Przekształcenie jest nieliniowe, więc Y nie jest jednostajny: P(Y ≤ 1) = 1/2, a nie 1/4.", 0.5),
    ("Gęstość Y: f(y) = 1/(4√y) dla y ∈ (0, 4].", 0.5),
    ("Gęstość, 1/(4√y), nieliniowe, jakobian, dystrybuanta.", 0),
    ("Y ma rozkład jednostajny na [0, 4], gęstość 1/4. Przekształcenie nieliniowe, jakobian, dystrybuanta, "
     "pierwiastek.", 0),
])
def test_function_of_uniform_needs_reason_and_closed_form_density(answer: str | None, expected: float) -> None:
    _check("prawd-u-zmienna-losowa-i-jej-funkcja", answer, expected)


_BATCH = (
    "mat-dzialania", "logika-ukladanka", "prob-bayes-maszyny", "rozum-ciag", "stat-h-srednia-a-mediana-dochnen",
    "logika-rycerze", "mac-u-wartosci-wlasne-potegi", "rozum-v-zdanie-prawdziwe-ale-bezuzyteczne", "edge-2-plus-2",
    "edge-trzy-przelaczniki", "prob-monty-hall", "rozum-u-relacja-nieprzechodnia", "stat-percentyl",
    "zagadka-kompas-przeklenstwo", "mac-v-transpozycja-a-obrot", "rozum-v-wytarta-liczba", "mat-pitagoras",
    "edge-wiek-odwrotnie", "stat-rozklad-dwumianowy", "v-top-zarowka", "v-top-macierz-fibonacci", "zagadka-sprzedawca",
    "mat-procent-skladany-lata", "log-planowanie-wiezienie", "prawd-u-zmienna-losowa-i-jej-funkcja",
)


@pytest.mark.parametrize("key", _BATCH)
def test_prompt_alone_does_not_pass(key: str) -> None:
    from localbench.scoring import PASS_THRESHOLD

    task = get_task(key)
    assert task is not None
    score, detail = evaluate_response_b(task, task.prompt)
    assert score < PASS_THRESHOLD, detail
