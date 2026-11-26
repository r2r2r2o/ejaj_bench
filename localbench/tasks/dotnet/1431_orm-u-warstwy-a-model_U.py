"""orm-u-warstwy-a-model — ORM: encje przeciekają do całej aplikacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-warstwy-a-model", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: encje przeciekają do całej aplikacji",
             prompt=(
                 "Klasy encji są używane w interfejsie, w logice i w testach, a każda zmiana "
                 "schematu wymusza zmiany wszędzie. Opisz podział odpowiedzialności i koszty "
                 "wprowadzenia go."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["oddziel", "rozdziel", "granic", "warstw", "mapowan", "przekształc", "przeksztalc"],
                 ["model dziedzin", "domenow", "model domenow", "obiekt dziedzin", "biznesow", "reguły", "reguly"],
                 ["dto", "model odczytu", "model widoku", "projekcj", "osobny typ", "kontrakt"],
                 ["koszt", "narzut", "duplikacj", "mapowan", "więcej kodu", "wiecej kodu", "złożonośc", "zlozonosc"],
                 ["zależnośc", "zaleznos", "kierunek", "odwrócen", "odwrocen", "nie zna", "izolacj"],
             ]),
             solution=(
                 "Postulat: ENCJA obsługuje trwałość, MODEL DZIEDZINY reguły, DTO/model odczytu "
                 "komunikację z warstwą prezentacji — i każdy z nich ma inny cykl życia. "
                 "Rozdzielenie daje: niezależność od narzędzia trwałości, brak „magicznych” "
                 "zapisów w warstwie widoku, prostsze testy i możliwość zmiany schematu bez "
                 "ruszania interfejsu. Koszty są realne: NARZUT MAPOWANIA (więcej kodu i "
                 "miejsce na błąd), DUPLIKACJA pól, ryzyko, że model dziedzinowy stanie się "
                 "kopią encji bez wartości. Rozstrzygnięcie zależy od złożoności: w małej "
                 "aplikacji encje wystarczą, w dużej granica się opłaca. Ważny jest KIERUNEK "
                 "ZALEŻNOŚCI: model dziedzinowy nie może znać narzędzia trwałości, a to wymaga "
                 "ODWRÓCENIA zależności i kontraktów. Wniosek: nie „zawsze warstwy”, ale "
                 "świadoma decyzja z policzonym kosztem."
             ),
             expect="Rozdzielenie encji, modelu i DTO; brak zależności modelu od trwałości, koszt to mapowanie i duplikacja.")
]


def fill() -> None:
    register(_T)
