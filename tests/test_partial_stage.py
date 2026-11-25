import json
from pathlib import Path
from localbench.quality import _evaluate
from localbench.tasks import get_task


def test_partial_review_0156_0158_0170():
    fpt = get_task('alg-u-sparametryzowany')
    bad = 'FPT ma czas n^{f(k)} i wykładnik zależny od k. XP ma czas f(k)·n^c ze stałym wykładnikiem niezależnym od k. Parametry: treewidth i vertex cover.'
    assert _evaluate(fpt, fpt.solution)[0] == 1
    assert _evaluate(fpt, bad)[0] < 1
    assert _evaluate(fpt, fpt.solution + ' FPT nie ma czasu n^{f(k)} jako swojej ogólnej definicji.')[0] == 1
    copies = get_task('algorytmika-u-koszt-amortyzowany')
    bad = 'Amortyzowana seria: podwojenie i realokacja, pojedynczy najgorszy koszt O(n). Zawsze suma kopiowania wynosi mniej niż n. Dzięki temu średni koszt jest stały O(1), około 2 operacji na dodanie.'
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[copies.key]
    assert _evaluate(copies, copies.solution)[0] == 1
    assert _evaluate(copies, bad)[0] < 1
    assert _evaluate(copies, old)[0] < 1
    assert _evaluate(copies, copies.solution + ' Liczba kopii nie jest mniejsza niż n dla dowolnego n.')[0] == 1
    assert _evaluate(copies, copies.solution + ' Jeśli n jest potęgą dwóch, liczba kopii jest mniejsza niż n.')[0] == 1
    push = get_task('git-v-praca-rownolegla')
    assert _evaluate(push, push.solution)[0] == 1
    old_push = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[push.key]
    assert _evaluate(push, old_push)[0] < 1
    valid_push = 'Jeśli wypychają własne gałęzie, oba push mogą się udać; ten sam plik nie wywołuje konfliktu podczas push. Przy rozbieżnych commitach do tej samej zdalnej gałęzi drugi push zostanie odrzucony; trzeba fetch oraz merge/rebase i rozwiązać ewentualne konflikty. Pomagają częste małe zmiany i komunikacja.'
    assert _evaluate(push, valid_push)[0] == 1
    assert _evaluate(push, push.solution + ' Każdy drugi push zawsze powoduje konflikt pliku niezależnie od gałęzi.')[0] < 1


def test_0177_more_sufficient_conditions():
    t = get_task('wniosk-u-dowody-rozkladowe')
    prefix = 'Nie wynika. A={0}, B={0,1}, C={0,2}. '
    for condition in ('A=B', 'B=A', 'B=C', 'C=B', 'B ⊆ A', 'B ⊆ C', 'B ∪ C = C'):
        assert _evaluate(t, prefix + 'Dodatkowy warunek ' + condition + ' wystarczy.')[0] == 1, condition
    for condition in ('A=C', 'A ⊆ B', 'A ⊆ C', 'B ⊇ A'):
        assert _evaluate(t, prefix + 'Dodatkowy warunek ' + condition + ' wystarczy.')[0] == 0, condition
    for clause in ('Warunek B ⊆ A nie wystarczy.', 'Warunek B ⊆ A jest niewystarczający.', 'Warunek B ⊆ A nie gwarantuje wniosku.'):
        assert _evaluate(t, prefix + clause)[0] == 0, clause
    assert _evaluate(t, t.solution)[0] == 1


def test_0177_sufficient_conditions_exhaustive_small_universe():
    universe = (0, 1, 2)
    sets = [set(v for bit, v in enumerate(universe) if mask & (1 << bit))
            for mask in range(1 << len(universe))]
    for a in sets:
        for b in sets:
            for c in sets:
                if not (a <= b and a <= c):
                    continue
                conditions = (a == b, b == c, b <= a, b <= c, b | c == c)
                if any(conditions):
                    assert b <= c
