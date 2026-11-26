"""test_1286_known_wrong_domain_claims_not_full — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_known_wrong_domain_claims_not_full():
    cases={
      'nuget-h-transitive-a-pin':'NuGet stosuje najwyższą wersję w grafie 2.0; bezpośredni 1.0 nie przypina. NU1605 i kompatybilność.',
      'olap-h-rollup-vs-cube':'ROLLUP daje 3 zestawy (a,b), (a). CUBE daje 4 zestawy (a,b), (a), (b). Liczba wierszy zależy od danych. Razem daje to 5 grup.',
      'nhibernate-h-sesja-a-lazy':'Lazy kolekcja, sesja zamknięta. Fetch, DTO i Hibernate.Initialize(kolekcja).',
    }
    for key,answer in cases.items():
        score,detail=_evaluate(get_task(key),answer)
        assert score<1,(key,detail)

