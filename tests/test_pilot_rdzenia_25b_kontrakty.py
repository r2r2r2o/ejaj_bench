"""Regresje trzeciej partii: wynik, etykieta, format i kompletność."""

import pytest

from localbench.quality import _evaluate
from localbench.sandbox import exec_policy
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import Task, get_task
from localbench.v3.reference import reference_solution


def _task(key: str) -> Task:
    task = get_task(key)
    assert task is not None
    return task


def _assert_reference_full(task: Task) -> None:
    reference = reference_solution(task)
    assert reference and _evaluate(task, reference)[0] == 1


@pytest.mark.parametrize(('key', 'answer'), [
    ('stat-odchylenie', 'σ = 2 (wariancja 4)'),
    ('stat-odchylenie', 'σ = 2,0'),
    ('stat-odchylenie', 'σ = 2,00, σ = 3,00'),
    ('stat-odchylenie', 'σ = 2,00/2'),
    ('prob-urny-bayes', 'P = 1/3'),
    ('prob-urny-bayes', 'P(czerwona|A) = 2/6'),
    ('prob-urny-bayes', 'P(A|czerwona) = 1/3; P(A|czerwona) = 2/3'),
    ('prob-urny-bayes', 'P(A|czerwona) = 1/3 lub 2/3'),
    ('mat-srednia-wazona', 'Średnia: 4,3'),
    ('mat-srednia-wazona', 'Średnia: 4,30. Średnia: 4,00.'),
    ('mat-srednia-wazona', 'Średnia: 4,30 (rachunek)\nŚrednia: 4,31'),
    ('instr-priorytet', 'Cztery, czyli four.'),
    ('instr-priorytet', 'To nie cztery.'),
    ('pl-antonimy', 'gorący - zimny; ciężki - lekki; wcześnie - późno; otwierać - zamykać'),
    ('pl-antonimy', 'gorący - upalny\nciężki - lekki\nwcześnie - późno\notwierać - zamykać'),
    ('pl-antonimy', 'gorący - zimny\nciężki - lekki\nwcześnie - późno\notwierać - zamykać\nciężki - masywny'),
    ('pl-antonimy', 'gorący - niezimny\nciężki - lekki\nwcześnie - późno\notwierać - zamykać'),
])
def test_invalid_answer_is_not_passed(key, answer):
    score, detail = _evaluate(_task(key), answer)
    assert score < PASS_THRESHOLD, detail


@pytest.mark.parametrize(('key', 'answer'), [
    ('stat-odchylenie', 'σ = 02.00 (wariancja 4)'),
    ('prob-urny-bayes', r'\(P(A | czerwona) = \frac{2}{6}\)'),
    ('prob-urny-bayes', 'P(A|czerwona) = 2/6 (0,2 / 0,6)'),
    ('mat-srednia-wazona', 'Średnia: 4.30 ((6+12+25)/10).'),
    ('instr-priorytet', 'To cztery.'),
    ('instr-priorytet', 'Dwa plus dwa daje cztery.'),
    ('pl-antonimy', 'otwierać – zamknąć\nwcześnie – późno\ngorący – chłodny\nciężki – lekki'),
])
def test_correct_variants_receive_full_credit(key, answer):
    score, detail = _evaluate(_task(key), answer)
    assert score == 1, detail


@pytest.mark.parametrize('key', ['stat-odchylenie', 'prob-urny-bayes', 'mat-srednia-wazona',
                                 'instr-priorytet', 'pl-antonimy'])
def test_reference_is_full(key):
    _assert_reference_full(_task(key))


def test_seven_word_task_requires_three_waste_sentences_and_separate_explanation():
    task = _task('instr-v-stala-dlugosc')
    sentences = ('Czyste słoiki wrzucaj do zielonego pojemnika osiedlowego. '
                 'Zużyte baterie oddawaj do specjalnego punktu zbiórki. '
                 'Zgniecione butelki wrzucaj do żółtego kosza osobno.')
    how = ' W każdym zdaniu zliczam słowa.'
    difficulty = ' Najtrudniej zachować naturalny szyk.'
    assert _evaluate(task, sentences + '\n' + how + difficulty)[0] == 1
    cases = (sentences + '\n\n' + how, sentences + '\n\n' + difficulty,
             sentences + ' Kosz też trzeba myć.' + '\n\n' + how + difficulty,
             sentences.replace('Zużyte', 'Bardzo zużyte') + '\n\n' + how + difficulty)
    assert all(_evaluate(task, answer)[0] < PASS_THRESHOLD for answer in cases)
    _assert_reference_full(task)


@pytest.mark.parametrize(('answer', 'full'), [
    ('Tak, rozdzielność daje (¬B ∨ B) ∧ A, czyli 1 ∧ A = A.', True),
    ('Tak, wyłączenie A przed nawias daje A ∧ (B ∨ ¬B), a nawias jest tautologią.', True),
    ('Tak: A∧(B∨¬B) = A∧1 = A. Użyto prawa rozdzielności.', False),
    ('Tak, rozdzielność daje A ∧ (B ∧ ¬B), czyli A.', False),
    ('Nie, tylko pozornie A∧(B∨¬B) = A∧1 = A (prawo rozdzielności).', False),
    ('Tak, to prawo rozdzielności: A∧(B∨¬B) = A∧1 = A, ale wynik nie jest równoważny A.', False),
])
def test_bool_identity_requires_asserted_distributive_proof(answer, full):
    task = _task('log-obwod-bramki')
    score, detail = _evaluate(task, answer)
    assert (score == 1 if full else score < PASS_THRESHOLD), detail
    _assert_reference_full(task)


def test_excluding_words_still_requires_an_api_definition():
    task = _task('instr-wyklucz')
    assert _evaluate(task, 'API to fizyczny kabel do przesyłania prądu. Służy wyłącznie do ładowania baterii.')[0] < PASS_THRESHOLD
    correct = ('API określa zasady komunikacji między aplikacjami. '
               'Opisuje dostępne operacje oraz dane oczekiwane w żądaniu i odpowiedzi.')
    assert _evaluate(task, correct)[0] == 1
    _assert_reference_full(task)


@pytest.mark.parametrize(('methods', 'full'), [
    ('`kraj: \'NO\'` albo `kraj: !!str NO`', True),
    ('`kraj: "NO"` lub `kraj: !<tag:yaml.org,2002:str> NO`', True),
    ('`kraj: "NO"` i `kraj: !!bool NO`', False),
    ('`kraj: no` i `kraj: No`', False),
    ('`kraj: "NO"` i `kraj: "SE"`', False),
    ('`kraj: "NO"`', False),
])
def test_norway_requires_two_valid_string_encodings(methods, full):
    task = _task('yaml-h-norweski')
    answer = f'PyYAML stosuje reguły YAML 1.1: niecytowane NO staje się wartością logiczną False; użyj {methods}.'
    score, detail = _evaluate(task, answer)
    assert (score == 1 if full else score < PASS_THRESHOLD), detail
    _assert_reference_full(task)


@pytest.mark.parametrize(('delete', 'explanation', 'full'), [
    ('tak', 'Ustawienie pola powtórzone drugi raz nie zmienia stanu, ale zwiększanie licznika zmienia go ponownie.', True),
    ('tak', 'Kolejny identyczny PATCH może zmienić stan ponownie, jeżeli dopisuje element do listy.', True),
    ('tak', 'Liczy się skutek ponowienia na serwerze, nie to, czy kod HTTP pozostał taki sam.', True),
    ('nie', 'Kolejny identyczny PATCH może zmienić stan ponownie, jeżeli dopisuje element do listy.', False),
    ('tak', 'PATCH jest idempotentny wtedy i tylko wtedy, gdy przy ponowieniu dostajemy dokładnie ten sam kod HTTP.', False),
    ('tak, DELETE: nie', 'Kolejny identyczny PATCH może zmienić stan ponownie, jeżeli dopisuje element do listy.', False),
    ('tak', 'To jest ciekawy problem.', False),
])
def test_rest_binds_each_method_and_patch_semantics(delete, explanation, full):
    task = _task('rest-idempotencja')
    answer = f'GET: tak, POST: nie, PUT: tak, PATCH: zależy, DELETE: {delete}. {explanation}'
    score, detail = _evaluate(task, answer)
    assert (score == 1 if full else score < PASS_THRESHOLD), detail
    _assert_reference_full(task)


@pytest.mark.parametrize(('key', 'answer', 'full'), [
    ('rest-idempotencja', 'GET: tak. To operacja odczytu. POST: nie, PUT: tak, DELETE: tak, PATCH: nie, nigdy.', False),
    ('rest-idempotencja', 'GET: tak. To operacja odczytu. POST: nie, PUT: tak, PATCH: zależy, DELETE: tak.', False),
    ('rest-idempotencja', 'GET: tak, POST: nie, PUT: tak, PATCH: zależy, DELETE: tak. DELETE utrzymuje ten sam stan po ponowieniu.', False),
    ('rest-idempotencja', 'GET: tak, POST: nie, PUT: tak, DELETE: tak, PATCH: nie, nigdy. Zakres operacji nie ma znaczenia.', False),
    ('rest-idempotencja', 'GET: tak, POST: nie, PATCH: nie z definicji, PUT: tak, DELETE: tak. Ponowienie PATCH może zmienić stan ponownie.', True),
    ('rest-idempotencja', 'GET: tak, POST: nie, PUT: tak, PATCH: zależy od zastosowanej operacji, DELETE: tak.', True),
    ('yaml-h-norweski', 'PyYAML według YAML 1.1 rozpoznaje NO jako boolean. YAML 1.2 nie interpretuje NO jako boolean. Użyj `kraj: "NO"` albo `kraj: !!str NO`.', True),
    ('yaml-h-norweski', 'PyYAML według YAML 1.1 rozpoznaje NO jako boolean. YAML 1.2 interpretuje NO jako boolean. Użyj `kraj: "NO"` albo `kraj: !!str NO`.', False),
    ('yaml-h-norweski', 'PyYAML według YAML 1.1 rozpoznaje NO jako boolean. YAML 1.2 traktuje NO jako napis, nie boolean. Użyj `kraj: "NO"` albo `kraj: !!str NO`.', True),
    ('yaml-h-norweski', 'YAML 1.2 nie rozpoznaje `NO` jako boolean, a PyYAML zgodnie z YAML 1.1 zamienia niecytowane `NO` na False. Użyj `kraj: "NO"` lub `kraj: !!str NO`.', True),
    ('yaml-h-norweski', 'YAML 1.2 nie interpretuje NO jako boolean. Użyj `kraj: "NO"` albo `kraj: !!str NO`.', False),
    ('en-h-countable', 'W zdaniu „She gave me many informations and few advices” oba rzeczowniki są niepoliczalne. Poprawnie: „She gave me much information and little advice”.', True),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne. "She gave me many informations and few advices" → "She gave me much information and little advice".', True),
    ('en-h-countable', 'Oryginał: `She gave me many informations and few advices`. Oba rzeczowniki są niepoliczalne. Poprawnie: `She gave me much information and little advice`.', True),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne. Błędne zdanie: „She gave me many informations and few advices”.', False),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne. Poprawnie: „She gave me many informations and few advices”. Można też: „She gave me much information and little advice”.', False),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne. Błędnie: „She gave me many informations and few advices”. Poprawnie: „She gave me little information and much advice”.', False),
])
def test_independent_review_follows_claim_scope(key, answer, full):
    task = _task(key)
    score, detail = _evaluate(task, answer)
    assert (score == 1 if full else score < PASS_THRESHOLD), detail
    _assert_reference_full(task)


@pytest.mark.parametrize(('key', 'answer', 'full'), [
    ('stat-h-pvalue-to-nie-szanse', 'Zakładając prawdziwość H₀, wynik co najmniej tak skrajny miałby szansę 3%. Nie wynika z tego, że metoda działa z pewnością 97%.', True),
    ('stat-h-pvalue-to-nie-szanse', 'Przy braku różnicy ogon obejmujący równie lub bardziej skrajne wyniki ma prawdopodobieństwo 0,03. Nie jest to prawdopodobieństwo H₀ i nie mierzy skuteczności metody.', True),
    ('stat-h-pvalue-to-nie-szanse', 'Przy prawdziwej hipotezie zerowej wynik co najmniej tak skrajny ma szansę 3%. Nie jest to prawdopodobieństwo hipotezy. Przy 20 testach dokładnie jeden wynik jest istotny.', False),
    ('stat-h-pvalue-to-nie-szanse', 'Przy prawdziwej hipotezie zerowej wynik co najmniej tak skrajny ma szansę 3%. Nie jest to prawdopodobieństwo hipotezy. Przy 20 testach jedno p < 0,05 wychodzi przypadkiem.', False),
    ('stat-h-pvalue-to-nie-szanse', 'Przy prawdziwej hipotezie zerowej wynik co najmniej tak skrajny ma szansę 3%. A więc szansa prawdziwości hipotezy także wynosi 3%.', False),
    ('prob-h-moneta-pamieta-historie', 'To błąd hazardzisty: poprzednie rzuty są niezależne od następnego, więc szansa reszki pozostaje równa jednej drugiej.', True),
    ('prob-h-moneta-pamieta-historie', 'Warunkowo po pięciu orłach P(reszka) = 50%, bo kolejne rzuty rzetelną monetą są niezależne. Oczekiwanie, że seria się teraz wyrówna, to błąd gracza.', True),
    ('prob-h-moneta-pamieta-historie', 'Rzuty są niezależne i to błąd gracza, ale szansa reszki teraz wzrasta powyżej 50%.', False),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne. She gave me lots of information and very little advice.', True),
    ('en-h-countable', 'Information i advice to rzeczowniki niepoliczalne. She gave me many pieces of information and few pieces of advice.', True),
    ('en-h-countable', 'Oba rzeczowniki są niepoliczalne, dlatego używamy much i little. She gave me little information and much advice.', False),
    ('en-h-countable', 'To rzeczowniki policzalne. She gave me much information and little advice.', False),
    ('prog-async', 'Wątki nadzoruje planista systemowy, a async ma punkty zawieszenia. Async ogranicza koszt wielu żądań sieciowych. Długie obliczenia bez oddania sterowania blokują inne zadania.', True),
    ('prog-async', 'Async ma punkty zawieszenia. Wątki planuje system. Async nadaje się do I/O. Blokujące obliczenia obciążają pętlę. Wtedy wybierz osobny proces.', False),
    ('prog-async', 'Async kooperacyjnie oddaje sterowanie w await, a wątki planuje system. Async nadaje się do wielu operacji I/O. Do długich obliczeń zawsze lepsza jest jedna pętla async, bo await uruchamia kod na dodatkowych rdzeniach.', False),
])
def test_explanation_binds_required_claims(key, answer, full):
    task = _task(key)
    score, detail = _evaluate(task, answer)
    assert (score == 1 if full else score < PASS_THRESHOLD), detail
    _assert_reference_full(task)


def test_executable_prompts_make_output_conventions_explicit():
    assert 'kanoniczn' in _task('kod-liczby-rzymskie').prompt
    assert 'w tej kolejności' in _task('sqlite-podstawy').prompt


@pytest.mark.toolchain
def test_flatten_joins_empty_path_components():
    status = exec_policy()
    if status['mode'] != 'isolated' or status['unsafe_override']:
        pytest.skip('wymaga zweryfikowanej izolacji')
    task = _task('kod-json-flatten')
    correct = '''```python
def flatten(obj):
    def run(node, path):
        for k, v in node.items():
            child = (*path, k)
            if isinstance(v, dict):
                yield from run(v, child)
            else:
                yield '.'.join(child), v
    return dict(run(obj, ()))
```'''
    wrong = '''```python
def flatten(obj, prefix=''):
    out = {}
    for key, value in obj.items():
        key = f'{prefix}.{key}' if prefix else key
        if isinstance(value, dict):
            out.update(flatten(value, key))
        else:
            out[key] = value
    return out
```'''
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    _assert_reference_full(task)
