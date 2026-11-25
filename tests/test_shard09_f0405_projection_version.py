"""Regresja F0405: ToList w projekcji — N+1 na EF Core 3.x, JOIN od EF 5.

Kategoryczne 'EF nie potrafi przełożyć na SQL' było fałszywe: od EF Core 5
ten sam kształt tłumaczy się zwykle na jeden LEFT JOIN (grozi kartezjan).
Prompt/referencja pinują wersję; g6 to dyskryminator wersji.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-u-n-plus-jeden-projekcja'
OLD_REFERENCE = (
    "Rzutowanie na TYP ANONIMOWY z `a.Ksiazki.ToList()` w środku `Select` całkowicie "
    "gubi wczytywanie powiązanych danych: EF nie potrafi przełożyć takiego "
    "wywołania na SQL, więc wykonuje zapytanie główne, a potem dla KAŻDEGO autora "
    "osobne zapytanie o książki — klasyczny problem N+1. `Include` (EAGER loading) "
    "działa tylko wtedy, gdy zapytanie ZWRACA encje; przy RZUTOWANIU/PROJEKCJI "
    "`Include` jest ignorowane, bo nie ma już encji, do której można dołączyć. "
    "Zamiast tego: projekcja, ale czysto SQL-owa (`Select(a => new { a.Nazwa, "
    "Ksiazki = a.Ksiazki.Select(k => k.Tytul) })`), albo `Include` + rzutowanie "
    "po stronie klienta. Przy tysiącach autorów po kilka tysięcy książek jedno "
    "wielkie zapytanie z JOINem puchnie (efekt kartezjański i duplikaty), więc "
    "stosujemy `AsSplitQuery()` — kilka ROZDZIELONYCH zapytań — oraz "
    "`AsNoTracking()` (bez ŚLEDZENIA encji, mniej pamięci) i PAGINACJĘ/"
    "STRONICOWANIE, żeby nie wciągać całości do pamięci."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_prompt_pins_version():
    assert 'EF Core 3.x' in (get_task(KEY).prompt or '')

def test_old_reference_loses_version_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83
