"""Regresje shardu 08: jawny format i powiązanie odpowiedzi z pozycjami."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.scoring import effective_score
from localbench.tasks._shard08_review import STRUCTURED

@pytest.mark.parametrize('key',sorted(STRUCTURED))
def test_current_reference_scores_full(key):
 task=get_task(key)
 assert _evaluate(task,task.solution)[0]==1

@pytest.mark.parametrize('key,answer',[
 ('prog-big-o','1) O(1), 2) O(log n), 3) O(n)'),
 ('mat-rzad','rząd = 1'),
 ('mat-macierz-jednostkowa','I3 ma jedynki na przekątnej i zera poza nią. A·I3 = 0'),
 ('mat-mnozenie-nieprzemienne','A·B = [[3,4],[1,2]], B·A = [[2,1],[4,3]]'),
 ('mat-mnozenie','A·B = [[19,22,43,50]]'),
 ('mat-transpozycja','Aᵀ = [[1,4,2,5,3,6]]'),
 ('basic-planety','Planety: Neptun, Uran, Saturn, Jowisz, Mars, Ziemia, Wenus, Merkury.'),
 ('basic-planety','Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun, Pluton.'),
 ('basic-pierwiastek-h2o','Wzór: H2O, Masa: 180 u.'),
 ('wiedza-geografia','1) Rysy, 2) Śniardwy, 3) Wisła'),
 ('basic-jednostki','1) 1000 m, 2) 3600 s, 3) 2048 B'),
])
def test_incorrect_labels_and_values_never_receive_full_credit(key,answer):
 assert _evaluate(get_task(key),answer)[0] < 1


def test_http_statuses_are_bound_to_own_lines_and_have_examples():
 t=get_task('prog-http')
 correct='301: trwałe przekierowanie, np. przeniesiona strona.\n401: brak uwierzytelnienia, np. nie podano tokenu.\n403: brak uprawnień, np. użytkownik bez roli.\n429: zbyt wiele żądań, np. przekroczony limit.'
 swapped=correct.replace('401: brak uwierzytelnienia','401: brak uprawnień').replace('403: brak uprawnień','403: brak uwierzytelnienia')
 assert _evaluate(t,correct)[0]==1
 assert _evaluate(t,swapped)[0]<1


def test_complexity_positional_permutation_is_rejected():
 t=get_task('prog-big-o')
 assert _evaluate(t,'1) O(log n), 2) O(n), 3) O(1)')[0]==1
 assert effective_score(_evaluate(t,'1) O(1), 2) O(log n), 3) O(n)')[0])==0


def test_single_rank_required_number_and_no_side_effects_from_explanation():
 t=get_task('mat-rzad')
 assert _evaluate(t,'rząd = 2')[0]==1
 assert _evaluate(t,'rząd = 1 (liczby 1, 2 i 3 występują w macierzy)')[0]==0


def test_unit_conventions_are_explicit():
 t=get_task('basic-jednostki')
 assert 'SI' in t.prompt and 'KiB' in t.prompt
 assert _evaluate(t,'1) 1000 m, 2) 3600 s, 3) 1000 B')[0]==1
 assert _evaluate(t,'1) 1000 m, 2) 3600 s, 3) 1024 B')[0]<1
