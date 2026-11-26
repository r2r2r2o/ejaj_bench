"""test_1039_remaining — wyodrębnione z tests/test_remaining_cross.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_remaining():
    examples=[
      ('fiz-v-opor-zastepczy','Szeregowo: 5 omów; równolegle: 20 omów. Przewodność jest odwrotnością oporu; więcej dróg oznacza mniejszy opór.'),
      ('fiz-u-praca-w-ukladzie-nieinercyjnym','Na peronie układ inercjalny: ciężar i napięcie nitki dają przyspieszenie poziome. W wagonie siła pozorna -ma daje równowagę. Kąt od pionu wynosi arctan(g/a).'),
      ('rozum-v-kto-zawsze-klamie','Pierwszy mówi prawdę, drugi kłamie. Sprzeczność znika, jeśli zdanie o obu kłamcach uznamy za prawdziwe.'),
      ('rozum-h-ryczalt-czy-godziny','5 godzin, wtedy obie firmy kosztują 1000 zł. Przy krótkiej pracy tańsza jest druga firma, bo działa bez opłaty stałej; jej stawka godzinowa wynosi 120 zł.'),
      ('fiz-h-masa-a-ciezar','Masa nie zmienia się: kilogram to nie niuton; ciężar wynosi 112 N, a waga sprężynowa wskaże 11,4 kg.'),
      ('fiz-v-spadek-z-oporem','Opór powietrza rośnie z prędkością; przy prędkości granicznej równoważy ciężar i siła wypadkowa jest zerowa.'),
      ('rozum-u-trzy-etykiety','Wybieram pudełko oznaczone jabłka, nie mieszanki. Na pewno wystarczy jeden owoc: rozstrzyga, że w pudełku pomarańcze są jabłka, a w trzecim pomarańcze.'),
    ]
    for key,bad in examples:
        t=get_task(key)
        assert _evaluate(t,bad)[0]<2/3,(key,_evaluate(t,bad))
        assert _evaluate(t,t.solution)[0]==1,(key,_evaluate(t,t.solution))
        assert _evaluate(t,t.prompt)[0]<.5,key

