"""orm-u-model-a-wydajnosc — ORM: model wygodny w kodzie jest wolny w zapytaniach

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-u-model-a-wydajnosc", domain="orm", difficulty=5,
             tags=["statyczna"],
             title="ORM: model wygodny w kodzie jest wolny w zapytaniach",
             prompt=(
                 "Model obiektowy jest czytelny, ale raporty działają wolno, a zapytania generowane "
                 "przez warstwę są nieefektywne. Opisz, gdzie postawić granicę i jakie "
                 "rozwiązania stosować."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["oddziel", "rozdziel", "granic", "warstw", "osobn", "nie zgina", "nie zginaj"],
                 ["zapytań", "zapytan", "sql", "native", "ręczn", "reczn", "widok", "procedur"],
                 ["projekcj", "dto", "model odczytu", "tylko potrzebn", "tylko potrzebne", "kolumn"],
                 ["mapowan", "mapowac", "wynik", "rezultat", "przypisan", "konwersj"],
                 ["pomiar", "plan", "profil", "czas", "wąskie gardło", "waskie gardlo", "mierzenie"],
             ]),
             solution=(
                 "Granica: model obiektowy ma służyć ZAPISOWI i regułom, a nie RAPORTOM. Tam, "
                 "gdzie warstwa generuje nieefektywne ZAPYTANIA, trzeba zejść niżej: WIDOK, "
                 "zapytanie NATIVE/ RĘCZNE, PROCEDURA — i zmapować WYNIK na DTO. To nie jest "
                 "zdrada wzorca, tylko świadome oddzielenie ścieżki odczytu od ścieżki zapisu. "
                 "Zasady: (1) nie zginać MODELU pod raporty — to psuje reguły i czytelność; (2) "
                 "stosować PROJEKCJE z tylko POTRZEBNYMI KOLUMNami; (3) mierzyć: PLAN zapytania i "
                 "CZAS, bo „wolno” bywa skutkiem N+1, braku indeksu albo pobrania całego grafu; "
                 "(4) wyniki zapytań mapować jawnie, bo automatyczne przypisanie przy złożonych "
                 "kształtach bywa błędne. Kompromis: więcej kodu i dwóch modeli zamiast jednego, "
                 "ale w zamian przewidywalna wydajność i model, który nadal wyraża reguły. "
                 "Kolejność działań: najpierw POMIAR i indeksy, potem zapytania ręczne, a "
                 "przebudowa modelu na końcu."
             ),
             expect="Oddzielić ścieżkę odczytu od modelu; widoki i zapytania ręczne z mapowaniem na DTO, miarą jest plan i czas.")
]


def fill() -> None:
    register(_T)
