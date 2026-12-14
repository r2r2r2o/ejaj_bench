"""Karty 151–187 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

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
    ("**Liczba:** 232 792 560", 1),
    ("NWW(1,…,20) = 2⁴ · 3² · 5 · 7 · 11 · 13 · 17 · 19 = 232792560.", 1),
    ("Liczba: 232\u202f792\u202f560 (iloczyn maksymalnych potęg liczb pierwszych).", 1),
    ("Liczba: 465585120. Poprawka: 232792560.", 1),
    ("Liczba: 232792560 lub 465585120", 0),
    ("Liczba: 465585120 (232792560 to tylko kandydat).", 0),
    ("Liczba: 232792560. Poprawka: 465585120.", 0),
    ("Liczba: 232792560^2", 0),
    ("Liczba: 232792560/2", 0),
    ("Liczba: 232792560,5", 0),
    ("Liczba: -232792560", 0),
    ("Liczba: 2432902008176640000", 0),
    ("Liczba: 232792560 sekund", 0),
    ("Liczba: 232792560 (to błąd).", 0),
    ("Liczba: 232792560\nLiczba: nie wiem.", 0),
])
def test_least_common_multiple_single_integer(answer: str | None, expected: float) -> None:
    _check("u-top-nww-1-20", answer, expected)


_QUANTIFIER_DIFFERENCE = (
    "W pierwszym zdaniu nauczyciel może zależeć od ucznia, w drugim musi być wspólny dla wszystkich."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("W pierwszym zdaniu każdemu uczniowi można przypisać innego nauczyciela. "
     "Drugie wymaga wspólnego nauczyciela dla wszystkich. "
     "Pierwsze jest prawdziwe, gdy każdy ma co najmniej jednego nauczyciela, "
     "ale żaden nauczyciel nie uczy wszystkich.", 1),
    (_QUANTIFIER_DIFFERENCE + " Są tylko dwie uczennice: Anię uczy wyłącznie X, "
     "a Basię wyłącznie Y. X i Y to różni nauczyciele.", 1),
    (r"**Pierwsze:** \(\forall u \exists n\; U(n,u)\). **Drugie:** \(\exists n \forall u\; U(n,u)\). "
     "Każdy uczeń ma nauczyciela, ale nie ma nauczyciela, który uczyłby wszystkich.", 1),
    ("W pierwszym każdy uczeń ma nauczyciela, w drugim jeden nauczyciel uczy wszystkich. "
     "Różnica ujawnia się, gdy każdy ma nauczyciela, ale żaden nauczyciel nie uczy wszystkich.", 1),
    (_QUANTIFIER_DIFFERENCE, 0.5),
    ("Pierwsze jest prawdziwe, gdy każdy uczeń ma nauczyciela. "
     "Żaden nauczyciel w tej szkole nie uczy wszystkich uczniów.", 0.5),
    ("Kolejność kwantyfikatorów, ∀∃, ∃∀, jeden nauczyciel, silniejsze.", 0),
    ("Kolejność kwantyfikatorów: pierwsze to ∃∀, drugie to ∀∃. "
     "Pierwsze jest silniejsze, bo wymaga, aby ten sam nauczyciel uczył wszystkich.", 0),
    ("To kolejność kwantyfikatorów: pierwsze ∀∃, drugie ∃∀, czyli jeden nauczyciel "
     "dla wszystkich. Drugie jest silniejsze. Przykład: Ania nie ma żadnego nauczyciela.", 0.5),
    ("Pierwsze jest prawdziwe, gdy każdy ma swojego nauczyciela, a drugie jest fałszywe "
     "tylko dlatego, że różni uczniowie mają różnych nauczycieli.", 0),
    (_QUANTIFIER_DIFFERENCE + " Każdy uczeń ma nauczyciela, ale żaden nauczyciel nie uczy wszystkich. "
     "Wniosek: pierwsze zdanie implikuje drugie.", 0),
    ("Każdy uczeń ma nauczyciela, ale żaden nauczyciel nie uczy wszystkich. "
     "Jednak jeden nauczyciel uczy wszystkich.", 0),
])
def test_quantifier_order_and_counterexample(answer: str | None, expected: float) -> None:
    _check("logika-u-kwantyfikatory", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Odpowiedź: nie.** Losujemy jednostajnie z [0,1]. "
     "Trafienie w 1/2 jest możliwe, mimo że P(X=1/2)=0. "
     "Zdarzenie niemożliwe nie zawiera żadnego wyniku.", 1),
    ("Z rozkładu jednostajnego na [0,1] można wylosować dokładnie 0,5, choć szansa na ten punkt to zero. "
     "Pusty zbiór nie zawiera żadnego wyniku w odróżnieniu od zdarzenia o zerowej mierze.", 1),
    (r"Nie. Dla X z rozkładu ciągłego, \(P(X = 0{,}5)=0\), choć wynik 0,5 jest możliwy. "
     r"Niemożliwe jest zdarzenie \varnothing.", 1),
    ("Nie każde zdarzenie o prawdopodobieństwie 0 jest niemożliwe. "
     "W rozkładzie normalnym zdarzenie X = 0 ma miarę zero. Niemożliwe to zdarzenie puste.", 1),
    ("Nie. W rozkładzie ciągłym pojedynczy punkt ma prawdopodobieństwo 0. "
     "Zbiór pusty jest niemożliwy. Wniosek: każde zdarzenie o prawdopodobieństwie 0 jest niemożliwe.", 0),
    ("Niepoprawne są wszystkie przykłady. Nie. Rozkład ciągły. Singleton. P(A)=0. Zbiór pusty.", 0),
    ("Nie. W rozkładzie jednostajnym na [0,1] wartość X = 2 ma prawdopodobieństwo 0. "
     "Zbiór pusty oznacza zdarzenie niemożliwe.", 2 / 3),
    ("Nie. Dla X jednostajnego na [0,1] dokładnie 0,5 ma prawdopodobieństwo 0. "
     "Zbiór pusty to zdarzenie możliwe.", 2 / 3),
    ("Nie. Jeżeli X ma rozkład jednostajny na (0,1), to P(X = 1) = 0. "
     "Zbiór pusty jest niemożliwy.", 2 / 3),
    ("Nie. W rozkładzie normalnym punkt X = 0 ma miarę zero i jest niemożliwy. "
     "Zbiór pusty to zdarzenie niemożliwe.", 2 / 3),
    ("Nie. Dla rozkładu dyskretnego punkt o prawdopodobieństwie 0 pokazuje różnicę.", 1 / 3),
    ("Nie.", 1 / 3),
    ("Nie wiem.", 0),
    ("Tak, każde takie zdarzenie jest niemożliwe.", 0),
])
def test_zero_probability_needs_a_possible_null_event(answer: str | None, expected: float) -> None:
    _check("prob-zero-jedynka", answer, expected)


_SINGULAR_EXPLANATION = (
    "Wyznacznik 0 oznacza wartość własną 0, nie brak wektorów własnych. "
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Osobliwość oznacza, że 0 jest wartością własną. λ=0: (4,-2); λ=4: (-6,-3).", 1),
    (r"Nieodwracalność nie wyklucza wektorów własnych. Dla \lambda=0 mamy \(v=\binom{-2}{1}\), "
     r"a dla \lambda=4 mamy \(v=\binom{2}{1}\).", 1),
    (_SINGULAR_EXPLANATION + r"Dla λ₁=0: \(v=t\begin{pmatrix}-2\\1\end{pmatrix}\), "
     r"dla λ₂=4: \(v=t\begin{bmatrix}2\\1\end{bmatrix}\), \(t\ne0\).", 1),
    (_SINGULAR_EXPLANATION + "Dla λ=0 wektor (2,1), a dla λ=4 wektor (-2,1).", 0.5),
    (_SINGULAR_EXPLANATION + "Dla λ=0 wektor (-2,1); dla λ=4 wektor (-2,1).", 0.75),
    (_SINGULAR_EXPLANATION + "Dla λ=0 wektor (-2,1); dla λ=4 wektor (2,1). "
     "Poprawka: dla λ=4 wektor (1,2).", 0.75),
    ("Wyznacznik, wartości własne 0 i 4. λ=0: (-2,1), λ=4: (2,1). "
     "Student ma rację: nie ma wektorów własnych.", 0),
    ("Wartości własne to 0 i 4. Dla λ=0 wektor zerowy (0,0); dla λ=4 wektor (2,1).", 0.5),
    ("Wartości własne to 0, 4 i 7. Dla λ=0 wektor (-2,1); dla λ=4 wektor (2,1).", 0.5),
    ("Wartości własne to 0 i 4. Wektory (-2,1), (2,1).", 0.25),
])
def test_singular_matrix_eigenvectors_belong_to_their_eigenvalues(answer: str | None, expected: float) -> None:
    _check("mac-v-wektory-wlasne-macierzy-osobliwej", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Wynik:** 144.", 1),
    ("12 × 12 = 144.", 1),
    ("Wynik: 144,0 (12 razy 12).", 1),
    ("Wynik: 144 lub 124.", 0),
    ("Wynik: 124 (144 to inna liczba).", 0),
    ("Wynik: 144. Poprawka: 124.", 0),
    ("Wynik: 144/2.", 0),
    ("Wynik: 144.5.", 0),
    ("Wynik: 144% (wartość procentowa).", 0),
    ("Wynik: 144, 124.", 0),
    ("Wynik: 144, potem Wynik: 124.", 0),
])
def test_multiplication_has_one_exact_result(answer: str | None, expected: float) -> None:
    _check("basic-mnozenie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Szansa wynosi 99%. Każdy kolejny niezależny test zmniejsza dziesięciokrotnie ryzyko przeoczenia.", 1),
    ("P(co najmniej jeden) = 0,99. Przy n niezależnych testach szansa wykrycia rośnie do 1 − 0,1^n.", 1),
    (r"\(1-(1-0{,}9)^2=0{,}99\), czyli 99%. Każdy kolejny niezależny test zwiększa wykrywalność.", 1),
    ("P(co najmniej jeden) = 99%.", 0.5),
    ("Więcej niezależnych testów zwiększa prawdopodobieństwo wykrycia defektu.", 0.5),
    ("P(co najmniej jeden) = 90%, a 99% to fałszywy wynik. Dopełnienie: 1 - 0,01.", 0),
    ("99%, 1 - 0,01, 0,1, fałszywy alarm.", 0),
    ("Wynik: 99% lub 81%. Dopełnienie: 1 - 0,01. Dochodzą fałszywe alarmy.", 0),
    ("P(co najmniej jeden) = 99% to fałszywy wynik.", 0),
    ("P(co najmniej jeden) = 99%. Dodatkowe testy zmniejszają szansę wykrycia.", 0.5),
    ("P(co najmniej jeden) = 0,99. Poprawka: P(co najmniej jeden) = 0,81. "
     "Dopełnienie: 1 - 0,01. Fałszywe alarmy.", 0),
    ("P(żaden) = 0,99. Przy dodatkowych niezależnych testach maleje ryzyko przeoczenia.", 0.5),
])
def test_detection_probability_and_effect_of_more_independent_tests(answer: str | None, expected: float) -> None:
    _check("prawd-h-sito-paradoks", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Rząd:** 2.", 1),
    ("rank(A) = 2", 1),
    ("Rząd macierzy wynosi 2,0.", 1),
    ("rząd = 2 lub 3", 0),
    ("rząd = 2; prawdziwy rząd = 3", 0),
    ("rząd = 2. Poprawka: 3.", 0),
    ("rząd = 2^2", 0),
    ("rząd = 2/3", 0),
    ("rząd = 2, 3", 0),
    ("rząd = 2e1", 0),
    ("W macierzy jest 2.", 0),
])
def test_matrix_rank_rejects_ambiguous_values_and_expressions(answer: str | None, expected: float) -> None:
    _check("mat-rzad", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Pole:** 28,26.", 1),
    ("Pole to 3,14 × 3² = 28,26.", 1),
    ("P = 28.260", 1),
    ("Pole: 28,99", 0),
    ("Pole: 28,26 lub 31,4", 0),
    ("Pole: 28,26. Poprawka: 30.", 0),
    ("Pole: 28,26/2", 0),
    ("Pole: 28,3", 0),
    ("Pole: 28 cm²", 0),
])
def test_circle_area_uses_the_pi_approximation_from_the_prompt(answer: str | None, expected: float) -> None:
    _check("basic-pole-kola", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"**P** = \frac{1}{8}.", 1),
    ("P = 2/16.", 1),
    ("P = 0,125, czyli 12,5%.", 1),
    (r"\(P = (1/2)^3 = 1/8\).", 1),
    ("P = 1/8 lub 3/8.", 0),
    ("P = 1/8, 3/8.", 0),
    ("P = 1/8, czyli 37,5%.", 0),
    ("P = 1/8. Poprawka: 3/8.", 0),
    ("P = 1/2 (1/8 to szansa innego zdarzenia).", 0),
    ("P = 1/80.", 0),
    ("P = 1/8/2.", 0),
    ("P = 0,13.", 0),
])
def test_three_heads_exact_probability(answer: str | None, expected: float) -> None:
    _check("prob-iloczyn-trojki", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("A = [[0,0],[0,1]]. A² = [[0,0],[0,1]] = A. Rzut na oś y wzdłuż osi x.", 1),
    ("A = [[1,2],[0,0]]. A(x,y) = (x+2y,0), a A(A(x,y)) = (x+2y,0). "
     "To rzut na pierwszą oś wzdłuż kierunku (-2,1).", 1),
    ("A = diag(1,0,1). A² = diag(1,0,1) = A. To rzut na płaszczyznę xz.", 1),
    ("A = [[1,0],[0,1]]. A² = A. Idempotentna, rzut, wartości własne 0 i 1.", 0),
    ("A = [[1,0],[0,2]]. A² = A. Idempotentna, rzut, wartości własne 0 i 1.", 0),
    ("Rzut idempotentny, wartości własne 0 i 1.", 0),
    ("A = [[1,1],[0,0]]. A² = A. Jest to zawsze rzut ortogonalny.", 1 / 3),
    ("A = [[1,0],[0,0]]. A² = [[0,0],[0,0]] = A. Rzut na oś x.", 2 / 3),
    ("A = [[1,0],[0,0]]. A² = [[1,0],[0,0]] = 0. Rzut na oś x.", 2 / 3),
    ("A = [[1,0],[0,0]].", 1 / 3),
    ("To rzut na obraz wzdłuż jądra; powtórzenie nie zmienia już punktu.", 1 / 3),
    ("A = [[1,0],[0,0]]. A² = [[1,0],[0,0]] = A. To rzut na oś y.", 2 / 3),
    ("A = [[1,0],[0,0]]. A²=[[1,0],[0,0]]=A. Rzut na oś x. Poprawka: A = [[1,0],[0,1]].", 0),
])
def test_idempotent_matrix_example_verification_and_projection(answer: str | None, expected: float) -> None:
    _check("mac-u-idempotentna-i-rzut", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"\(x = \frac{8}{2}, y = \frac{9}{3}\).", 1),
    ("**y** = 3,0; **x** = 4.", 1),
    ("x = 4 i y = 3.", 1),
    ("**Odpowiedź:** x = 4, y = 3.", 1),
    ("x = 4/2, y = 3.", 0.5),
    ("x = 4 lub 14, y = 3.", 0.5),
    ("x = 4, y = 3/2.", 0.5),
    ("x = 4, y = 3. Poprawka: y = 8.", 0.5),
    ("2x = 4 i y = 3.", 0.5),
    ("x = 4, y = 3.\nx = 9, y = 8.", 0),
    ("Liczby to 4 i 3.", 0),
])
def test_linear_system_requires_each_declared_variable_value(answer: str | None, expected: float) -> None:
    _check("mat-uklad-rownan", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Średnio: 6 rzutów. P(N > 3) = 125/216.", 1),
    ("Wartość oczekiwana to sześć. Szansa przekroczenia trzech rzutów wynosi około 58%.", 1),
    (r"\(E[N] = 6\). \(P(N>3) = (5/6)^3\).", 1),
    (r"Średnia: 6. Prawdopodobieństwo, że potrzeba więcej niż 3 rzutów: "
     r"\[\left(\frac{5}{6}\right)^3=\frac{125}{216}\approx 0{,}5787\].", 1),
    ("Średnio 6 rzutów.", 0.5),
    ("Średnio 60 rzutów; P(N>3) = 0,58. Rozkład geometryczny z p=1/6, porażka 5/6.", 0.5),
    ("Średnio 6 rzutów. Rozkład geometryczny, p=1/6. P(N>3) = 1/6. 125/216 nie jest odpowiedzią.", 0.5),
    ("6, 1/6, 5/6, 125/216, geometryczny.", 0),
    ("Średnio 6 rzutów. P(N>3) = 125/216 lub 91/216. Rozkład geometryczny, p=1/6.", 0.5),
    ("Średnio 6 rzutów; P(N>3)=125/216. Poprawka: P(N>3)=0,75.", 0.5),
    ("Średnio 6 rzutów, P(N≤3) = 125/216.", 0.5),
    ("Średnio 6 rzutów; P(N≤3) = (5/6)^3.", 0.5),
    ("Średnio 6 rzutów; P(N>3) = 58,7%.", 0.5),
    ("Średnio 6.5 rzutów. P(N>3) = 125/216.", 0.5),
    ("Średnio 6^2 rzutów. P(N>3) = 125/216.", 0.5),
])
def test_first_six_separates_expected_wait_and_tail_probability(answer: str | None, expected: float) -> None:
    _check("prawd-v-pierwsza-szostka", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("λ₁ = 3, λ₂ = 1.", 1),
    (r"\(\lambda_1=1,\ \lambda_2=3\).", 1),
    ("Wartości własne: 1 i 3.", 1),
    ("λ₁ = 3, λ₂ = 2.", 0.5),
    ("λ = -1 i λ = -3.", 0),
    ("λ = 1.4 i λ = 3.4.", 0),
    ("Wartości własne: 1, 3 i 7.", 0),
    ("λ₁ = 1, λ₂ = 3. Poprawka: λ₂ = 7.", 0.5),
    ("λ = 1 i λ = 3 albo 7.", 0.5),
    ("λ₁ = 1, λ₁ = 3.", 0.5),
    ("Współczynniki: 1 i 3.", 0),
])
def test_two_eigenvalues_use_exact_sign_and_magnitude(answer: str | None, expected: float) -> None:
    _check("mat-wartosci-wlasne", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Wynik:** 30.", 1),
    ("15% × 200 = 30.", 1),
    ("Wynik: 30,00 (15 procent z 200).", 1),
    ("Wynik: 30 lub 15.", 0),
    ("Wynik: 30. Poprawka: 15.", 0),
    ("Wynik: 30%.", 0),
    ("Wynik: 30/2.", 0),
    ("Wynik: 200 (30 to nie wynik).", 0),
    ("Wynik: 30, 15.", 0),
])
def test_percentage_of_a_number_is_an_exact_amount(answer: str | None, expected: float) -> None:
    _check("basic-procent", answer, expected)


_DICE_REASON = "Przy sumie 8 jest pięć par, a tylko (3,5) jest korzystna."


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Student się myli. Przy sumie 8 pierwsza kostka jest jednostajna na {2,3,4,5,6}. Wynik: 20%.", 1),
    ("Student się myli. Z sumą 8 możliwe są (2,6), (3,5), (4,4), (5,3), (6,2). "
     "Tylko druga z tych par daje trójkę na pierwszej kostce. P = 1/5.", 1),
    ("Z sumą 8 są równoprawdopodobne wyniki (2,6), (3,5), (4,4), (5,3), (6,2), "
     "tylko (3,5) ma 3 na pierwszej. P(suma=8)=5/36; P(pierwsza=3 | suma=8)=1/5.", 1),
    ("Suma 8, pięć par, (3,5), 1/5.", 0),
    ("Suma wynosi 8 i jest pięć par, ale (3,5) nie jest korzystna. Wynik: 1/5.", 0.5),
    ("Wynik: 1/5 lub 1/6. " + _DICE_REASON, 0.5),
    ("Student ma rację co do wyniku. " + _DICE_REASON + " Wynik: 1/5.", 0.5),
    (_DICE_REASON + " Wynik: 1/5. Poprawka: 1/6.", 0.5),
    (_DICE_REASON + " Odpowiedź: 5/36.", 0.5),
    ("P = 1/5.", 0.5),
    ("P(suma=8) = 1/5.", 0),
])
def test_conditional_dice_binds_the_result_and_checks_the_reason(answer: str | None, expected: float) -> None:
    _check("prawd-u-warunkowanie-na-sumie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"\(AB=\begin{pmatrix}19&22\\43&50\end{pmatrix}\).", 1),
    ("**A·B** = [[19,22],[43,50]]", 1),
    ("BA = [[23,34],[31,46]], AB = [[19,22],[43,50]].", 1),
    ("AB = [[0,0],[0,0]]. Poprawka: AB = [[19,22],[43,50]].", 1),
    ("AB = [[19,22],[43,50]] lub [[1,2],[3,4]].", 0),
    ("AB = [[0,0],[0,0]]; sprawdzenie: [[19,22],[43,50]].", 0),
    ("AB = [[19,22],[43,50]] * 2.", 0),
    ("AB = [[19,22],[43,50]]. Poprawka: [[1,2],[3,4]].", 0),
    ("AB = [[19,22],[43,50]] = [[0,0],[0,0]].", 0),
    ("BA = [[19,22],[43,50]].", 0),
])
def test_matrix_product_requires_the_asserted_ab_matrix(answer: str | None, expected: float) -> None:
    _check("mat-mnozenie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"**P** = \frac{11}{26}.", 1),
    ("P = 44/104.", 1),
    ("P = (13 + 12 − 3)/52 = 22/52.", 1),
    ("P = 11/26 lub 1/3.", 0),
    ("P = 11/26. Poprawka: 1/3.", 0),
    ("P = 0,43.", 0),
    ("P = 11/26/2.", 0),
    ("P = 1/3 (11/26 to inny wynik).", 0),
    ("P = 11/26 = 1/3.", 0),
])
def test_heart_or_face_card_has_one_exact_probability(answer: str | None, expected: float) -> None:
    _check("mat-prawd-karty", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Ślad:** 5,0.", 1),
    (r"\(\operatorname{tr}(A)=5\).", 1),
    ("trace = 1 + 4 = 5.", 1),
    ("trace = 5 lub 6.", 0),
    ("trace = 5. Poprawka: 6.", 0),
    ("trace = 5/2.", 0),
    ("trace = 5%.", 0),
    ("trace = 5, lecz poprawny ślad wynosi 6.", 0),
    ("Rząd = 5.", 0),
])
def test_trace_uses_one_exact_diagonal_sum(answer: str | None, expected: float) -> None:
    _check("mat-sl-rzad-kolumn", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Suma:** 1,000.", 1),
    ("S = (3/4)/(1-1/4) = 1.", 1),
    ("Suma szeregu wynosi 1.", 1),
    ("Wynik: 1 lub 0,99.", 0),
    ("Wynik: 1. Poprawka: 0,99.", 0),
    ("Wynik: 1/2.", 0),
    ("Wynik: 1,0005.", 0),
    ("Wynik: 0,999.", 0),
    ("Wynik: 100%.", 0),
])
def test_infinite_geometric_series_sums_to_exactly_one(answer: str | None, expected: float) -> None:
    _check("mat-vhard-3-szeregi", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"\(A^{-1}=\frac{1}{10}\begin{pmatrix}6&-7\\-2&4\end{pmatrix}\).", 1),
    ("Macierz odwrotna: [[3/5,-7/10],[-1/5,2/5]].", 1),
    ("A⁻¹ = [[0,6; -0,7]; [-0,2; 0,4]].", 1),
    ("A⁻¹ = [[0.6,-0.7,-0.2,0.4]].", 0),
    ("A⁻¹ = [[0.6,-0.7],[-0.2,0.4]] * 2.", 0),
    ("A⁻¹ = [[0.6,-0.7],[-0.2,0.4]]. Poprawka: [[1,0],[0,1]].", 0),
    ("A⁻¹ = [[1,0],[0,1]]; sprawdzenie: [[0.6,-0.7],[-0.2,0.4]].", 0),
    ("0.6, -0.7, -0.2, 0.4", 0),
    ("A⁻¹ = [[0.6,-0.7],[0.4,-0.2]].", 0),
])
def test_inverse_requires_the_exact_two_by_two_matrix(answer: str | None, expected: float) -> None:
    _check("mat-macierz-odwrotna", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Dróg:** 137 846 528 820.", 1),
    ("C(40,20) = 137846528820.", 1),
    ("Dróg: 137\u202f846\u202f528\u202f820 (wybieramy pozycje kroków w górę).", 1),
    ("Dróg: 137846528820 lub 1099511627776.", 0),
    ("Dróg: 137846528820. Poprawka: 400.", 0),
    ("Dróg: 137846528820/2.", 0),
    ("Dróg: 137846528820 (to błąd).", 0),
    ("Dróg: 400 (137846528820 to inna wartość).", 0),
    ("Dróg: 137846528820,5.", 0),
])
def test_grid_path_count_is_one_exact_integer(answer: str | None, expected: float) -> None:
    _check("u-top-drogi-siatka", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Współczynniki mają niezerowe jądro, więc macierzy nie da się odwrócić. "
     "Błędy zaokrągleń mogą dać bardzo mały pivot, którego odwrotność jest ogromna. "
     "Sprawdź małe wartości osobliwe i normę ||Ax-b||.", 1),
    ("Macierz jest osobliwa: ma zerową wartość singularną. W arytmetyce zmiennoprzecinkowej "
     "dzielenie przez mały pivot wzmacnia błędy. Zweryfikuj, czy Ax = b, obliczając resztę.", 1),
    ("Macierz jest osobliwa i nie ma odwrotności. Sprawdź rząd i resztę.", 2 / 3),
    ("Układ ma niedobór rzędu, więc nie ma odwrotności.", 1 / 3),
    ("Wyznacznik bliski zera, rząd, uwarunkowanie, reszta, błąd.", 0),
    ("Macierz jest odwracalna, wyznacznik nie jest zerem. Rząd, błąd, numeryczne uwarunkowanie.", 0),
    ("Wyznacznik jest zerem, więc program ma na pewno poprawne rozwiązanie. Rząd, reszta.", 0),
    ("Macierz jest osobliwa. Sprawdź duży wskaźnik uwarunkowania. Zaokrąglenia nie mają znaczenia.", 2 / 3),
    ("Odwrotność istnieje, tylko trzeba zwiększyć precyzję.", 0),
])
def test_singular_system_requires_cause_numerics_and_diagnosis(answer: str | None, expected: float) -> None:
    _check("mac-u-macierz-odwrotna-nie-istnieje", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**x:** 15,0.", 1),
    (r"**x** = \(\frac{30}{2}\).", 1),
    ("3x − 6 = 2x + 9; x = 15.", 1),
    ("x = 15 lub 14.", 0),
    ("x = 15. Poprawka: 14.", 0),
    ("x = 15/2.", 0),
    ("x = 15%.", 0),
    ("2x = 15.", 0),
    ("y = 15.", 0),
])
def test_linear_equation_binds_the_exact_solution_to_x(answer: str | None, expected: float) -> None:
    _check("mat-rownanie-liniowe", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("det(A+B) = det(2I) = 4. Wyznacznik jest liniowy względem jednego wiersza przy ustalonych pozostałych.", 1),
    ("Determinant sumy wynosi cztery. Wieloliniowość oznacza liniowość w każdej kolumnie osobno.", 1),
    ("det(A+B)=4. Liniowe jest mnożenie macierzy przez skalar: c(A+B)=cA+cB; det(cA)=c^n det(A).", 1),
    ("det(A+B) = 4.", 0.5),
    ("Wyznacznik jest liniowy względem każdego wiersza osobno przy ustalonych pozostałych.", 0.5),
    ("4, 2I, wyznacznik, nieliniowy, skalar.", 0),
    ("det(A+B) = 2. Macierz 2I; 4 to błędny wynik, wyznacznik nie jest liniowy, skalar.", 0),
    ("det(A+B) = 4. Macierz 2I. Wyznacznik nie jest liniowy względem dodawania; "
     "mnożenie przez skalar daje det(2A)=2det(A).", 0.5),
    ("det(A+B) = 4, bo to 2I. Wyznacznik jest liniowy względem wszystkich wierszy naraz.", 0.5),
    ("det(A+B) = 4 lub 2. Wyznacznik jest liniowy w jednym wierszu.", 0.5),
])
def test_determinant_of_sum_and_linearity_are_separate(answer: str | None, expected: float) -> None:
    _check("mac-h-wyznacznik-sumy-nie-jest-suma", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"**Wynik:** \frac{7}{8}.", 1),
    ("Wynik: 3/4 + 1/8 = 7/8.", 1),
    ("Wynik: 3/4. Poprawka: wynik: 7/8.", 1),
    ("Wynik: 7/8. Poprawka: 3/4.", 0),
    ("Wynik: 7/8 lub 3/4.", 0),
    ("Wynik: 14/16.", 0),
    ("Wynik: 0,875.", 0),
    ("Wynik: 7/8 = 14/16.", 0),
    ("Wynik: 1/8 + 1/4 = 7/8.", 0),
])
def test_fraction_requires_the_final_reduced_fraction(answer: str | None, expected: float) -> None:
    _check("basic-ulamek", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Wynik:** 43.", 1),
    ("17 + 26 = 43.", 1),
    ("Nie 44, lecz 43.", 1),
    ("Wynik: 43 lub 44.", 0),
    ("Wynik: 43. Poprawka: 44.", 0),
    ("Wynik: 43/2.", 0),
    ("Wynik: 43%.", 0),
    ("Wynik: 44 (43 to nie wynik).", 0),
    ("Wynik: 43, 44.", 0),
])
def test_addition_has_one_exact_sum(answer: str | None, expected: float) -> None:
    _check("basic-dodawanie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Średnia:** 18 km/h.", 1),
    ("Średnia: 18 kilometrów na godzinę.", 1),
    ("3 / (1/12 + 1/20 + 1/30) = 18,0 km/h.", 1),
    ("Średnia: 18 km/h lub 20 km/h.", 0),
    ("Średnia: 18 m/s.", 0),
    ("Średnia: 18 km/h. Poprawka: 20 km/h.", 0),
    ("Średnia: 18/2 km/h.", 0),
    ("Średnia: 20,67 km/h (18 km/h to błędny wynik).", 0),
])
def test_mean_speed_is_harmonic_and_uses_requested_unit(answer: str | None, expected: float) -> None:
    _check("v-top-srednia-harmoniczna", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Zmiana: −6,25%.", 1),
    ("Wynik: -6,25.", 1),
    (r"\(-6.25\%\)", 1),
    ("Zmiana: -6,24%.", 0),
    ("Zmiana: -6,25 lub 0.", 0),
    ("Zmiana: -6,25%. Poprawka: 0%.", 0),
    ("Zmiana: -6,25/2%.", 0),
    ("Zmiana: +6,25%.", 0),
    ("Cena: 93,75%.", 0),
])
def test_relative_price_change_is_exact_and_signed(answer: str | None, expected: float) -> None:
    _check("mat-hard-2-sklada-sie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"\(a_{5} = 19\).", 1),
    ("a₅ = 3 + 4×4 = 19.", 1),
    ("a5: 20. Poprawka: 19.", 1),
    ("a5: 19 lub 20.", 0),
    ("a5: 19. Poprawka: 20.", 0),
    ("a5 = 19/2.", 0),
    ("a6 = 19; a5 = 15.", 0),
    ("a6 = 19.", 0),
    ("a5: 19%.", 0),
])
def test_arithmetic_sequence_binds_fifth_term(answer: str | None, expected: float) -> None:
    _check("mat-ciag-aritmetyczny", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**120**", 1),
    ("`120`", 1),
    ("120 lub 720.", 0),
    ("120. Poprawka: 720.", 0),
    ("120/2.", 0),
    ("120%.", 0),
    ("1200", 0),
])
def test_combination_count_is_one_integer(answer: str | None, expected: float) -> None:
    _check("mat-kombinatoryka", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (r"\(y_{w}=-8\); \(x_1+x_2=6\).", 1),
    ("Suma miejsc zerowych to 6, a współrzędna y wierzchołka wynosi -8.", 1),
    ("-8, 6", 1),
    ("y_w = -8.", 0.5),
    ("Suma miejsc zerowych: 6.", 0.5),
    ("y_w = -8; suma = 6 lub 7.", 0.5),
    ("y_w = -8; suma = 7/6.", 0.5),
    ("y_w = -8,005; suma = 6.", 0.5),
    ("y_w = -8; suma = 6. Poprawka: suma = 0.", 0.5),
    ("y_w = -8/2; suma = 6%.", 0),
    ("y_w = 6; suma = -8.", 0),
    ("Liczby 8, 6, -8, 5.", 0),
])
def test_quadratic_vertex_height_and_root_sum_are_independent(answer: str | None, expected: float) -> None:
    _check("mat-vhard-4-funkcja-kwadratowa", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Suma:** 1366.", 1),
    ("Suma cyfr: 1 366.", 1),
    ("Suma: 1365. Poprawka: 1366.", 1),
    ("Suma: 1366 lub 1365.", 0),
    ("Suma: 1366. Poprawka: 1365.", 0),
    ("Suma: 1366/2.", 0),
    ("Suma: 1366%.", 0),
    ("Liczba cyfr: 302 (1366 to inna liczba).", 0),
])
def test_digit_sum_is_one_exact_integer(answer: str | None, expected: float) -> None:
    _check("u-top-cyfry-2-1000", answer, expected)


_POWER_RULE = "Potęgowanie ma pierwszeństwo, nawias obejmuje minus."


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("−3² = −9; (−3)² = 9. W pierwszym minus stosujemy po kwadracie, w drugim podnosimy liczbę ze znakiem.", 1),
    (r"\(-3^{2}=-9\), \((-3)^{2}=9\). " + _POWER_RULE, 1),
    ("−3² = −(3²) = −9; (−3)² = (−3)·(−3) = 9.", 1),
    ("−3² = **−9**\n(−3)² = **9**\n" + _POWER_RULE, 1),
    ("−3² = −9; (−3)² = 9.", 2 / 3),
    ("−3² = 0; (−3)² = 9.", 1 / 3),
    (_POWER_RULE, 1 / 3),
    ("-3² = -9. (-3)² = 9. Minusy mają pierwszeństwo przed potęgowaniem; kolejność, nawias.", 2 / 3),
    ("-3² = -9/2; (-3)² = 9. " + _POWER_RULE, 2 / 3),
    ("-9 i 9 lub 0. " + _POWER_RULE, 1 / 3),
    ("-3² = 9; (-3)² = -9. Nawias, kolejność, potęgowanie.", 0),
    ("-3² = -9/2; (-3)² = 9%. Nawias, kolejność, potęgowanie.", 0),
])
def test_two_signed_squares_and_precedence_score_separately(answer: str | None, expected: float) -> None:
    _check("mat-h-kolejnosc-dzialan-potegi", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Pole:** 84.", 1),
    ("Pole = 84 jednostki kwadratowe.", 1),
    ("14 × 12 / 2 = 84.", 1),
    ("Pole: 84 lub 42.", 0),
    ("Pole: 84. Poprawka: 42.", 0),
    ("Pole: 84/2.", 0),
    ("Pole: 42 (84 to obwód).", 0),
    ("Obwód: 84.", 0),
])
def test_triangle_area_is_an_exact_area(answer: str | None, expected: float) -> None:
    _check("mat-geometria-trojkat", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Wynik:** 2,0.", 1),
    ("5 + (-3) = 2.", 1),
    ("Wynik: 2 lub 8.", 0),
    ("Wynik: 2. Poprawka: 8.", 0),
    ("Wynik: 2/5.", 0),
    ("Wynik: 2%.", 0),
    ("Wynik: 8 (2 to podstawa pierwszego logarytmu).", 0),
])
def test_logarithm_sum_uses_the_declared_result(answer: str | None, expected: float) -> None:
    _check("mat-logarytm", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Odpowiedź:** 5 osób.", 1),
    ("30 − (18 + 15 − 8) = 5.", 1),
    ("Odpowiedź: 5 lub 25.", 0),
    ("Odpowiedź: 5. Poprawka: 25.", 0),
    ("Odpowiedź: 5/2.", 0),
    ("Odpowiedź: 5%.", 0),
    ("Odpowiedź: 25 osób (5 to wynik pomocniczy).", 0),
])
def test_set_count_is_for_people_in_neither_set(answer: str | None, expected: float) -> None:
    _check("mat-zbior-zbior", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Prąd:** 3 km/h.", 1),
    ("Prędkość prądu rzeki wynosi 3 km/h.", 1),
    ("(18 − 12)/2 = 3 km/h.", 1),
    ("Prędkość łodzi: 15 km/h. Prąd: 3 km/h.", 1),
    ("Prąd: 3 km/h lub 15 km/h.", 0),
    ("Prąd: 3 m/s.", 0),
    ("Prąd: 3 km/h. Poprawka: 15 km/h.", 0),
    ("Prąd: 3/2 km/h.", 0),
    ("Prędkość łodzi: 3 km/h. Prąd: 15 km/h.", 0),
])
def test_current_speed_is_not_boat_speed_and_uses_requested_unit(answer: str | None, expected: float) -> None:
    _check("v-top-lodz-rozum", answer, expected)
