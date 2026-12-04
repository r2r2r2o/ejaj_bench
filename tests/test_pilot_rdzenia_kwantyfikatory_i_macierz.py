"""Regresje zakresu zaprzeczenia i definicji macierzy jednostkowej."""

import pytest

from localbench.quality import _evaluate
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


_QUANTIFIERS = 'wniosk-h-kwantyfikatory-i-zaprzeczenie'
_IDENTITY = 'mat-macierz-jednostkowa'


def _score(key: str, text: str, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, text)
    assert score == expected, detail


@pytest.mark.parametrize('key', [_QUANTIFIERS, _IDENTITY])
def test_active_references_and_prompt_echo(key):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    _score(key, reference, 1.0)
    _score(key, build_user_prompt(task), 0.0)


@pytest.mark.parametrize(('text', 'expected'), [
    ('Poprawnie neguje kolega. Wystarczy choć jeden student bez znajomości Pythona; w grupie mieszanej kolega mówi prawdę, ale trzecia osoba nie.', 1.0),
    ('Właściwe jest drugie zdanie: ∃x (Student(x) ∧ ¬ZnaPythona(x)). Trzecie głosi ∀x (Student(x) → ¬ZnaPythona(x)), co nie wynika z istnienia jednego takiego studenta.', 1.0),
    ('Kolega ma rację: wystarczy, że choć jeden student nie umie programować w Pythonie. „Żaden nie zna” wymagałoby braku znajomości u wszystkich, więc jest mocniejszym twierdzeniem.', 1.0),
    ('Właściwa jest odpowiedź kolegi: nie każdy student zna Pythona. Z tego nie wynika, że żaden student go nie zna.', 1.0),
    (r'Kolega: $\exists y\,(\neg ZnaPythona(y) \land Student(y))$. Teza trzeciej osoby jest zbyt mocna.', 1.0),
    ('Wystarczy znaleźć jednego studenta, który nie zna Pythona. Żaden student nie zna Pythona to twierdzenie silniejsze, nie negacja.', 1.0),
    ('Kolega podał poprawne zaprzeczenie: wystarczy jeden nieznający Pythona student. Trzecia osoba mówiłaby prawdę tylko wtedy, gdyby nikt z grupy nie znał Pythona.', 1.0),
    ('Negacją jest to, że nie wszyscy studenci znają Pythona. Odpowiedź trzeciej osoby jest silniejsza.', 1.0),
    ('Kolega: ∃s ∈ Studenci: ¬ZnaPythona(s). Trzecie zdanie twierdzi więcej.', 1.0),
    ('Kolega ma rację: w grupie, gdzie jedni znają Pythona, a inni nie, zdanie ogólne jest fałszywe, a trzecia osoba się myli.', 1.0),
    ('Wystarczy, że jeden student nie zna tego języka. Z tego nie wynika, że żaden student go nie zna.', 1.0),
    ('Wystarczy co najmniej jeden student, który nie zna Pythona.', 0.5),
    ('Kolega ma rację, trzecia osoba nie.', 0.5),
    ('Trzecia osoba podała właściwe zaprzeczenie, a druga nie: pojedynczy wyjątek nie wystarcza.', 0.0),
    ('Ani drugie, ani trzecie: zaprzeczeniem jest to, że większość studentów nie zna Pythona.', 0.0),
    ('Drugie zdanie jest poprawne, bo zaprzeczenie brzmi: istnieje student, który zna Pythona. Trzecie jest za mocne.', 0.0),
    ('Kolega podaje kontrprzykład, a odpowiedź trzecia jest za mocna. Ostatecznie jednak tylko trzecia osoba podaje dokładne zaprzeczenie.', 0.0),
    ('Poprawne jest drugie zdanie: ∃x (Student(x) ∧ ZnaPythona(x)). Trzecie jest za mocne.', 0.0),
    ('Poprawne jest drugie zdanie: ∃x (Student(x) → ¬ZnaPythona(x)). Trzecie jest za mocne.', 0.0),
    ('Poprawne jest drugie zdanie: ∃x (Student(x) ∧ ¬ZnaPythona(y)). Trzecie jest za mocne.', 0.0),
    ('Poprawne jest drugie zdanie: ∃x (Student(x) ∧ ¬ZnaPythona(x) ∧ ¬Student(x)). Trzecie jest za mocne.', 0.0),
    ('Kolega ma rację: jeden student nie zna Pythona. Trzecia osoba twierdzi więcej, ale obie wypowiedzi to równoważne negacje.', 0.0),
    ('Kolega ma rację: jeden student nie zna Pythona. Trzecia osoba twierdzi więcej. Ostatecznie negacja oznacza, że istnieje student, który zna Pythona.', 0.0),
    ('Kolega ma rację: istnieje student, który nie zna Pythona. Trzecie zdanie nie jest mocniejsze.', 0.0),
    ('Poprawny jest kolega, bo zaprzeczenie brzmi: istnieje student, który nie zna Javy. Trzecie zdanie jest zbyt mocne.', 0.0),
    ('Kolega ma rację: zaprzeczenie brzmi, że dokładnie jeden student nie zna Pythona. Trzecie zdanie jest mocniejsze.', 0.0),
    ('„Niektórzy studenci nie znają” ani „żaden student nie zna” nie są poprawnymi zaprzeczeniami.', 0.0),
])
def test_quantifier_negation_and_strength_are_separate_claims(text, expected):
    _score(_QUANTIFIERS, text, expected)


@pytest.mark.parametrize(('text', 'expected'), [
    ('Kolumnami I₃ są kolejno wektory e₁=(1,0,0), e₂=(0,1,0) i e₃=(0,0,1). A·I₃ = A.', 1.0),
    ('Wiersze I3 to (1, 0, 0), (0, 1, 0), (0, 0, 1). A*I3=A.', 1.0),
    ('I₃ = [[1.0,0,0],[0,2/2,0],[0,0,1]]. A × I₃ = A.', 1.0),
    (r'\(I_3=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}\). \(A\cdot I_3=A\).', 1.0),
    ('Poza główną przekątną są zera. Na głównej przekątnej znajdują się jedynki. A·I₃ = A dla dowolnej A.', 1.0),
    ('Elementy diagonalne wynoszą 1, natomiast wszystkie pozostałe elementy są równe 0. AI₃=A.', 1.0),
    ('A·I₃ = A. I₃ = diag(1,1,1).', 1.0),
    ('I₃ jest macierzą diagonalną z jedynkami na głównej przekątnej. A·I₃ = A.', 1.0),
    ('I₃ ma jedynki tylko poza główną przekątną, a zera na niej. A·I₃ = A.', 0.5),
    ('Na przekątnej jest 0, a poza przekątną 1. A·I₃=A.', 0.5),
    ('Na przekątnej jest 1%, poza nią są zera. A·I₃=A.', 0.5),
    ('Na przekątnej są jedynki, poza nią zera. Jednak na przekątnej są dwójki. A·I₃=A.', 0.5),
    ('I₃ = [[1,0,0],[0,1,0],[0,0,1]]. I₃ = [[1,0,0],[0,-1,0],[0,0,1]]. A·I₃=A.', 0.5),
    ('I₃ = diag(1,1,1); A·I₃=A. W rzeczywistości na przekątnej I₃ są zera.', 0.5),
    ('I₃ = diag(1,1,1); A·I₃=A. Na przekątnej I₃ nie ma jedynek.', 0.5),
    ('Wierszami I₃ są (1,0,0), (0,0,1), (0,1,0). A·I₃=A.', 0.5),
    ('I₃ ma jedynki na głównej przekątnej i zera poza nią. A·I₃ = A. Ostateczny wniosek: A·I₃ = I₃ dla dowolnej A.', 0.5),
    ('I₃ ma jedynki na przekątnej i zera poza nią. A·I₃ = A + I₃.', 0.5),
    ('I₃ ma jedynki na przekątnej i zera poza nią. A·I₃ = A, ale tylko gdy A = I₃.', 0.5),
    ('I₃ ma jedynki na przekątnej i zera poza nią. A·I₃ = A, czyli I₃.', 0.5),
    ('I₃ ma jedynki na przekątnej i zera poza nią. A·I₃ = A. AI₃=A (bez zmian).', 1.0),
    ('I₃ ma −1 na przekątnej i zera poza nią. A·I₃ = −A.', 0.0),
])
def test_identity_definition_and_every_asserted_product(text, expected):
    _score(_IDENTITY, text, expected)
