"""webforms-h-viewstate-rozmiar — WebForms: strona wysyła ogromne żądania zwrotne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-h-viewstate-rozmiar", domain="webforms", difficulty=3,
             tags=["edge", "statyczna"],
             title="WebForms: strona wysyła ogromne żądania zwrotne",
             prompt=(
                 "Formularz z dużą tabelą edytowalną zwalnia, a w każdym wierszu siedzi po kilka "
                 "pól. Przy każdym kliknięciu przeglądarka przesyła w obie strony znaczną ilość "
                 "danych, których użytkownik nie widzi. Wyjaśnij, skąd się biorą, i jak "
                 "zmniejszyć ich ilość bez psucia działania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["viewstate", "ukryw", "serializowan"],
                 ["kontrolk", "siatk", "grid", "wiersz"],
                 ["wyłącz", "wylacz", "na poziomie kontrolk", "selektywn"],
                 ["postback", "rozmiar", "bajt", "wielko"],
             ]),
             solution=(
                 "Dane w każdym żądaniu to VIEWSTATE — serializowany STAN wszystkich KONTROLEK "
                 "strony, przenoszony w ukrytym polu. Przy SIATCE z KONTROLKAMI w każdym WIERSZU "
                 "daje ROZMIAR rzędu setek KILOBAJTÓW, powtarzany przy każdym POSTBACKu. Ograniczenie: WYŁĄCZYĆ stan tam, gdzie nie jest potrzebny — "
                 "SELEKTYWNIE, na POZIOMIE KONTROLKI (dane odtwarzane z bazy przy każdym żądaniu "
                 "nie muszą podróżować), a nie globalnie na STRONIE, jeśli inne kontrolki go "
                 "potrzebują. Dodatkowo: zamiast siatki z kontrolkami w każdym wierszu użyć "
                 "lżejszego renderowania, dzielić stronicę, przenosić stan do pamięci serwera "
                 "(przy uważaniu na pamięć i identyfikację użytkownika) i włączyć kompresję. "
                 "Uwaga: wyłączenie stanu zmienia zachowanie — trzeba sprawdzić zdarzenia i "
                 "odtworzenie danych po odświeżeniu."
             ),
             expect="ViewState serializuje stan kontrolek i rośnie z siatką; wyłączać selektywnie na kontrolkach, stronicować.")
]


def fill() -> None:
    register(_T)
