"""ml-h-dokladnosc-mylaca — ML: model ma wysoki wskaźnik trafności i jest bezużyteczny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-h-dokladnosc-mylaca", domain="ml", difficulty=3,
             tags=["edge", "statyczna"],
             title="ML: model ma wysoki wskaźnik trafności i jest bezużyteczny",
             prompt=(
                 "Model rozpoznający rzadkie zdarzenie ma bardzo wysoki wskaźnik poprawnych "
                 "odpowiedzi, a w praktyce nie wykrywa niczego. Wyjaśnij, jak to możliwe, i "
                 "jaką metrykę podać zamiast niego."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["niezbalansowan", "niezbilansowan", "rzadk", "mniejszośc", "mniejszosc", "dominuj", "większośc", "wiekszosc"],
                 ["zawsze", "wszystko", "jedna klasa", "najczęstsz", "najczestsz", "stała odpowiedz", "stala odpowiedz"],
                 ["czułośc", "czulosc", "recall", "precyzj", "precision", "f1"],
                 ["macierz", "confusion", "pomyłek", "pomylek", "fałszyw", "falszyw", "trafien"],
             ]),
             solution=(
                 "Wskaźnik poprawnych odpowiedzi liczy wszystkie przypadki, a przy danych "
                 "NIEZBALANSOWANYCH klasa DOMINUJĄCA stanowi niemal całość zbioru. Model, który "
                 "ZAWSZE mówi „brak zdarzenia”, ma więc wysoki wskaźnik i zerową użyteczność — "
                 "rzadkiej klasy nie wykrywa nigdy. Trzeba patrzeć na metryki per klasa: "
                 "CZUŁOŚĆ (ile z rzeczywistych zdarzeń złapano), PRECYZJĘ (ile alarmów było "
                 "prawdziwych) i ich wypadkową; pełny obraz daje MACIERZ POMYŁEK z liczbą FAŁSZYWYCH "
                 "przeczeń i fałszywych alarmów. Wybór metryki zależy od kosztu obu błędów, nie "
                 "od tego, która wygląda lepiej."
             ),
             expect="Klasa dominująca daje wysoki wskaźnik przy zerowej czułości; czułość, precyzja i macierz pomyłek.")
]


def fill() -> None:
    register(_T)
