"""test_0284_selected — wyodrębnione z tests/test_audit_multi_domain.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_selected():
    cases=[
       ('ds-stos-kolejka','Stos działa LIFO: ostatnio dołożony element zdejmuje się jako pierwszy, np. przy sprawdzaniu nawiasów. Kolejka działa FIFO: element najwcześniej dodany wychodzi najpierw, np. w obsłudze klientów według kolejności przyjścia.','Stos działa FIFO dla nawiasów, kolejka LIFO dla klientów.'),
       ('fizyka-h-moc-a-energia','Pierwszy ma moc pięciokrotnie większą: P1/P2=(W/2)/(W/10)=5. Oba wykonały identyczną pracę; moc to W/t, czyli tempo jej wykonywania.','Pierwszy ma pięć razy większą moc i większą pracę.'),
       ('rozum-u-relacja-nieprzechodnia','Zawodnik3 jest najwyższy, a zawodnik1 najniższy: h3>h2>h1. Przechodniość relacji większości daje h3>h1; pułapka to odwrócenie sensu wypowiedzi o wzroście drugiego.','Zawodnik1 jest najwyższy, a zawodnik3 najniższy.'),
       ('rozum-v-wytarta-liczba','Wytarto: 3. Odejmuję sumę pozostałych od sumy całej setki: 100*101/2 - 5047 = 3.','Wytarto: 5. Suma 5050 - 5047 = 3.'),
       ('en-reading','During cluster failover, the newly introduced cache served outdated information.','During cluster failover the cache served correct data.'),
       ('ml-walidacja-krzyzowa','Dzielimy zbiór na k foldów. K razy uczymy na wszystkich poza jednym, a na pominiętym oceniamy; każdy fold raz pełni rolę walidacyjną. Raportujemy średnią z k ocen. Przy prognozowaniu szeregu losowe mieszanie pozwala uczyć się z późniejszych obserwacji i zawyża jakość. Stosujemy walk-forward: trening wyłącznie na historii, sprawdzian na kolejnych punktach.','k fold: test i trening, średnia wyników, brak dalszych wyjaśnień.'),
    ]
    for k,good,bad in cases:
        t=get_task(k)
        assert _evaluate(t,good)[0]==1,(k,'good',_evaluate(t,good))
        assert _evaluate(t,bad)[0]<2/3,(k,'bad',_evaluate(t,bad))
        assert _evaluate(t,t.solution)[0]==1,(k,'solution',_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,(k,'prompt',_evaluate(t,t.prompt))

